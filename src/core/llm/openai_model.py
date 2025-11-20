from typing import override

from openai import OpenAI

from src.core.config import settings
from src.core.llm.llm import LLM


class OpenAIModel(LLM):
    def __init__(self, model_name: str, system_prompt: str | None = None) -> None:
        super().__init__(model_name, system_prompt)

    @override
    def load(self) -> OpenAI:
        return OpenAI(api_key=settings.OPENAI_API_KEY)

    @override
    def generate(self, input: dict | str) -> str:  # type: ignore[override]
        # Accept both dict and str for flexibility, but use str internally
        prompt = input if isinstance(input, str) else str(input)
        response = self.model.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
        )
        content = response.choices[0].message.content
        return content if content is not None else ""


openai_model = OpenAIModel(model_name=settings.MODEL_NAME)
