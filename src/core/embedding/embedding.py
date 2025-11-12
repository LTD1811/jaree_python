import asyncio

from loguru import logger
from openai import AsyncOpenAI

from src.core.contants import EMBEDDING_MODEL_NAME, VECTOR_SIZE
from src.core.llm.openai_model import openai_model


class OpenAIEmbedding:
    def __init__(
        self,
        client: AsyncOpenAI,
        model_name: str = EMBEDDING_MODEL_NAME,
        dimensions: int = VECTOR_SIZE,
    ):
        self.client: AsyncOpenAI = client
        self.model_name = model_name
        self.dimensions = dimensions

    async def get_embedding(self, text: str) -> list[float]:
        response = await self.client.embeddings.create(
            model=self.model_name, input=text, dimensions=self.dimensions
        )
        if len(response.data) != 1:
            logger.error(
                f"Expected 1 embedding, got {len(response.data)}, query: {text!r}"
            )
            raise Exception(f"Error embedding for query: {text}")
        return response.data[0].embedding

    async def get_embeddings_batch(
        self, texts: list[str], max_concurrent: int = 10
    ) -> list[list[float]]:
        semaphore = asyncio.Semaphore(max_concurrent)  # noqa: F821

        async def limited_get_embedding(text: str) -> list[float]:
            async with semaphore:
                try:
                    return await self.get_embedding(text)
                except Exception as e:
                    logger.error(f"Failed to embed text: {text!r}, error: {str(e)}")
                    raise Exception(f"Embedding failed for text: {text}")

        try:
            return await asyncio.gather(
                *[limited_get_embedding(text) for text in texts],
                return_exceptions=False,
            )
        except Exception as e:
            logger.error(f"Error in concurrent embeddings: {str(e)}")
            raise Exception("Error processing batch embeddings")


openai_embedding = OpenAIEmbedding(client=openai_model)
