from typing import Optional, override

from openai import OpenAI

from src.core.config import settings
from src.core.llm.llm import LLM


class OpenAIModel(LLM):
    def __init__(self, model_name: str, system_prompt: Optional[str] = None) -> None:
        super().__init__(model_name, system_prompt)

    @override
    def load(self) -> OpenAI:
        return OpenAI(api_key=settings.OPENAI_API_KEY)

    @override
    def generate(self, input: str) -> str:
        response = self.model.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": input},
            ],
            temperature=0.7,
        )
        return response.choices[0].message.content


openai_model = OpenAIModel(model_name=settings.MODEL_NAME)
