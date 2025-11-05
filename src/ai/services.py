from src.core.llm.openai_model import openai_model


def score(*, prompt: str):
    return openai_model.generate(input=prompt)
