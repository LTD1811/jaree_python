from dataclasses import dataclass, field
from datetime import datetime

from pydantic import BaseModel

from src.utils.datetime import now


class Metadata(BaseModel):
    content: str


class ChunkEmbedding(BaseModel):
    id: str
    embedding: list[float]
    metadata: Metadata


@dataclass
class RetrievedChunk(Metadata):
    id: str = ""
    score: float = 0.0
    timestamp: datetime = field(default_factory=now)
