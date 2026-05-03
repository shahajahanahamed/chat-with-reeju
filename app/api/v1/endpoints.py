from collections.abc import Generator

from fastapi import APIRouter
from starlette.responses import StreamingResponse

from app.prompt.chat_prompt import USER_PROMPT, SYSTEM_PROMPT
from app.services.chat_service import ChatService

chat_router = APIRouter(
    prefix="/chat",
    tags=["chat"],
)

chat_service = ChatService()


@chat_router.post("/")
def generate_response(user_query: str) -> str:
    user_prompt = USER_PROMPT.format(user_input=user_query)
    return chat_service.generate_response(SYSTEM_PROMPT, user_prompt)


@chat_router.post("/stream")
def stream_response(user_query: str) -> Generator[str, None, None]:
    user_prompt = USER_PROMPT.format(user_input=user_query)

    return StreamingResponse(
        chat_service.stream_response(SYSTEM_PROMPT, user_prompt),
        media_type="text/plain"
    )
