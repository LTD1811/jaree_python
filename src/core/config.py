from pydantic_settings import BaseSettings, SettingsConfigDict


class CustomBaseSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


class Settings(CustomBaseSettings):
    # LLM
    OPENAI_API_KEY: str
    MODEL_NAME: str = "gpt-4.1"

    # Fastapi
    CORS_ORIGINS: list[str] = ["*"]
    CORS_ORIGINS_REGEX: str | None = None
    CORS_HEADERS: list[str] = ["*"]

    QDRANT_URL: str


settings = Settings()
