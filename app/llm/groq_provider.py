from collections.abc import Generator

from groq import Groq

from app.core.config import settings
from app.llm.llm_provider import LLMProvider


class GroqProvider(LLMProvider):
    """
       Groq implementation of LLMProvider.
       Handles normal and streaming responses from Groq.
    """

    def __init__(self) -> None:
        if not settings.GROQ_API_KEY:
            raise ValueError(f"No API key found for {settings.LLM_PROVIDER}")
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.GROQ_MODEL

    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=settings.LLM_TEMPERATURE,
            max_tokens=settings.LLM_MAX_TOKENS,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError(f"Empty response generated from {settings.LLM_PROVIDER}")

        return content.strip()

    def stream_response(self, system_prompt: str, user_prompt: str) -> Generator[str, None, None]:
        stream  = self.client.chat.completions.create(
            model=self.model,
            temperature=settings.LLM_TEMPERATURE,
            max_tokens=settings.LLM_MAX_TOKENS,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            stream=True
        )

        for chunk in stream:
            content = chunk.choices[0].delta.content

            if content:
                yield content