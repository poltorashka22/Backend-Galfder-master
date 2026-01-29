from galfder.api.infra.llm.pipeline import SendMessagePipeline
from galfder.api.models import LLMConfig
from galfder.api.models.chat import Chat
from galfder.api.models.message import Role, Message
from galfder.api.infra.llm.generator import generator


async def send_message(
    chat: Chat,
    content: str,
    role: Role = Role.USER,
) -> Message:
    """1. Сохраняем сообщение пользователя в чат.

        Message.objects.acreate(
            chat=chat,
            role=MessageRole.USER,
            content=payload.content
        )
    2. Выгружаем все сообщения из чата
        Message.export(
            chat=chat,
        )
    3. Выгружаем конфиг и системный промпт для чата LLMConfig.system_prompt_chat
        LLMConfig.system_prompt_chat
    4. Реализуем пайплайн SendMessagePipeline
    5. Сохраняем ответ LLM в чат
    6. Отдаем ответ
    """
    await Message.objects.acreate(chat=chat, role=Role.USER, content=content)

    history = await Message.export(chat=chat)
    llm_config = LLMConfig.objects.get()
    system_prompt = llm_config.system_prompt_chat

    pipeline = SendMessagePipeline(
        generator=generator, chat_history=history, system_prompt=system_prompt, user_message=content
    )
    llm_response = await pipeline.run()

    return await Message.objects.acreate(
        chat=chat,
        role=Role.ASSISTANT,
        content=llm_response.content
    )


