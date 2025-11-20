from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from src.core.llm.prompt import DEFAULT_SYSTEM_PROMPT


class LLM(ABC):
    def __init__(self, model_name: str, system_prompt: str | None = None) -> None:
        self.model_name: str = model_name
        self.model: Any = self.load()
        self.system_prompt: str = system_prompt if system_prompt else DEFAULT_SYSTEM_PROMPT

    @abstractmethod
    def load(self) -> Any:
        pass

    @abstractmethod
    def generate(self, input: dict[str, Any] | str) -> str:
        pass
