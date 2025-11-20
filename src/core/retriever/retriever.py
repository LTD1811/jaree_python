from src.core.embedding.embedding import openai_embedding
from src.core.qdrant.qdrant_store import qdrant_store
from src.core.qdrant.schemas import RetrievedChunk


class ContextRetriever:
    def __init__(self):
        self.embeddimg = openai_embedding
        self.qdrant = qdrant_store

    async def retrieve(
        self,
        query: str,
        collection: str,
        limit: int = 5,
    ) -> list[RetrievedChunk]:
        embedded_query = await self.embeddimg.get_embedding(query)
        results: list[RetrievedChunk] = await self.qdrant.search(
            query_vector=embedded_query,
            collection=collection,
            limit=limit,
        )
        return results
