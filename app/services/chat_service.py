from collections.abc import Generator

from app.llm.factory import LLMProviderFactory


class ChatService:

    def __init__(self) -> None:
        self.llm_provider = LLMProviderFactory.get_provider()

    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        return self.llm_provider.generate_response(system_prompt, user_prompt)

    def stream_response(self, system_prompt: str, user_prompt: str) -> Generator[str, None, None]:
        return self.llm_provider.stream_response(system_prompt, user_prompt)
