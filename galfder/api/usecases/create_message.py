from galfder.api.models.chat import Chat
from galfder.api.models.message import Message
from galfder.api.usecases.send_message import send_message
from galfder.api.schema import SendMessageResponseSchema


async def create_message(chat: Chat, content: str) -> SendMessageResponseSchema:
    """1. Вызываем send_message."""
    response = await send_message(chat=chat, content=content)

    return SendMessageResponseSchema(
        content=response.content,
        created_at=response.created_at
    )