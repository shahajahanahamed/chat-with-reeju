from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    LLM_PROVIDER: str = "groq"

    GROQ_API_KEY: str | None = None
    GROQ_MODEL: str = ""

    LLM_TEMPERATURE: float = 0.2
    LLM_MAX_TOKENS : int = 1000


    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
