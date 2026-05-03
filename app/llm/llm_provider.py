from abc import abstractmethod, ABC
from collections.abc import Generator


class LLMProvider(ABC):

    @abstractmethod
    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        pass

    @abstractmethod
    def stream_response(self, system_prompt: str, user_prompt: str) -> Generator[str, None, None]:
        pass
