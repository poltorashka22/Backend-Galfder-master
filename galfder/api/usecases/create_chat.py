from django.contrib.auth.models import User

from galfder.api.models.chat import Chat
from galfder.api.usecases.send_message import send_message
from galfder.api.schema import CreateChatSchema, CreateChatResponseSchema


async def create_chat(user: User, payload: CreateChatSchema) -> CreateChatResponseSchema:
    """1. Создаем чат.

    2. Вызываем send_message
    """
    chat = await Chat.objects.acreate(user=user, name=payload.name)
    response = await send_message(chat=chat, payload=payload)

    return CreateChatResponseSchema(
        chat=chat,
        content=response.content,
        created_at=response.created_at
    )

