from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from src.core.llm.prompt import DEFAULT_SYSTEM_PROMPT


class LLM(ABC):
    def __init__(self, model_name: str, system_prompt: Optional[str] = None) -> None:
        self.model_name: str = model_name
        self.model: Any = self.load()
        if system_prompt:
            self.system_prompt: str = system_prompt
        else:
            self.system_prompt: str = DEFAULT_SYSTEM_PROMPT

    @abstractmethod
    def load(self) -> Any:
        pass

    @abstractmethod
    def generate(self, input: Dict[str, Any]) -> str:
        pass
