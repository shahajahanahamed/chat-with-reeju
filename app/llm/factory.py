from app.core.config import settings
from app.llm.groq_provider import GroqProvider
from app.llm.llm_provider import LLMProvider


class LLMProviderFactory:

    @staticmethod
    def get_provider() -> LLMProvider:
        provider = settings.LLM_PROVIDER.lower().strip()
        if provider == "groq":
            return GroqProvider()

        raise ValueError(f"Unknown LLM Provider:{settings.LLM_PROVIDER}")
