from loguru import logger
from qdrant_client import AsyncQdrantClient
from qdrant_client.http.models import (
    Distance,
    Filter,
    PointStruct,
    ScoredPoint,
    VectorParams,
)

from src.core.config import settings
from src.core.contants import VECTOR_SIZE
from src.core.qdrant.schemas import ChunkEmbedding, RetrievedChunk


class QdrantStore:
    def __init__(self, url: str):
        self.client = AsyncQdrantClient(url=url)

    async def create_collection(self, collection: str, vector_size: int = VECTOR_SIZE):
        collections = await self.client.get_collections()
        collections = [c.name for c in collections.collections]
        collections = set(collections)
        if collection in collections:
            logger.info(f"collection {collection} already created")
        else:
            await self.client.create_collection(
                collection_name=collection,
                vectors_config=VectorParams(
                    size=vector_size,
                    distance=Distance.COSINE,
                ),
            )
            logger.info(f"collection {collection} created")

    async def delete_collection(self, collection: str):
        collections = await self.client.get_collections()
        collections = [c.name for c in collections.collections]
        collections = set(collections)
        if collection in collections:
            await self.client.delete_collection(collection_name=collection)
            logger.info(f"successfully delete collection {collection}")
        else:
            logger.info(f"collection {collection} not found")

    async def store_embeddings(
        self, collection: str, embedded_documents: list[ChunkEmbedding]
    ):
        points = [
            PointStruct(
                id=str(doc.id),
                vector=doc.embedding,
                payload=doc.metadata.model_dump(exclude_unset=True),
            )
            for doc in embedded_documents
        ]
        await self.client.upsert(collection_name=collection, points=points)

    async def search(
        self,
        query_vector: list[float],
        collection: str,
        limit: int = 10,
        **kwargs,
    ) -> list[RetrievedChunk]:
        filter = Filter()
        records = await self.client.search(
            collection_name=collection,
            query_vector=query_vector,
            limit=limit,
            with_payload=True,
            with_vectors=False,
            query_filter=filter,
            **kwargs,
        )
        documents = [self.from_record(record) for record in records]
        return documents

    def from_record(self, point: ScoredPoint):
        return RetrievedChunk(id=point.id, score=point.score, **point.payload)


qdrant_store = QdrantStore(settings.QDRANT_URL)
