import asyncio
from typing import Any

from loguru import logger
from openai import AsyncOpenAI

from src.core.contants import EMBEDDING_MODEL_NAME, VECTOR_SIZE


class EmbeddingError(Exception):
    """Custom exception for embedding errors."""


class OpenAIEmbedding:
    def __init__(
        self,
        client: AsyncOpenAI | Any,
        model_name: str = EMBEDDING_MODEL_NAME,
        dimensions: int = VECTOR_SIZE,
    ):
        self.client: AsyncOpenAI | Any = client
        self.model_name = model_name
        self.dimensions = dimensions

    async def get_embedding(self, text: str) -> list[float]:
        response = await self.client.embeddings.create(
            model=self.model_name, input=text, dimensions=self.dimensions
        )
        if len(response.data) != 1:
            logger.error(f"Expected 1 embedding, got {len(response.data)}, query: {text!r}")
            msg = f"Error embedding for query: {text}"
            raise EmbeddingError(msg)
        return response.data[0].embedding

    async def get_embeddings_batch(
        self, texts: list[str], max_concurrent: int = 10
    ) -> list[list[float]]:
        semaphore = asyncio.Semaphore(max_concurrent)

        async def limited_get_embedding(text: str) -> list[float]:
            async with semaphore:
                try:
                    return await self.get_embedding(text)
                except Exception as e:
                    logger.error(f"Failed to embed text: {text!r}, error: {e!s}")
                    msg = f"Embedding failed for text: {text}"
                    raise EmbeddingError(msg) from e

        try:
            return await asyncio.gather(
                *[limited_get_embedding(text) for text in texts],
                return_exceptions=False,
            )
        except Exception as e:
            logger.error(f"Error in concurrent embeddings: {e!s}")
            msg = "Error processing batch embeddings"
            raise EmbeddingError(msg) from e


# Import at the end to avoid circular dependency
from src.core.llm.openai_model import openai_model  # noqa: E402

openai_embedding = OpenAIEmbedding(client=openai_model)
