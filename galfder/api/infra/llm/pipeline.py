from dataclasses import dataclass

import structlog

from haystack.components.builders import ChatPromptBuilder
from haystack.components.generators.chat import OpenAIChatGenerator
from haystack.dataclasses import ChatMessage

from galfder.api.infra.llm.generator import generator
from galfder.api.infra.llm.schema import StructuredSuggestionSchema
from galfder.api.infra.llm.schema import StructuredSuggestionsSchema

logger = structlog.get_logger()


@dataclass(slots=True)
class ComparePipeline:
    generator: OpenAIChatGenerator

    async def run(
        self,
        system_prompt: str,
        original: str,
        template: str,
        question: str | None = None,
    ) -> list[StructuredSuggestionSchema]:
        """1. Закидываем все вместе в LLM.

        2. Отдаем ответ (structured)
        """
        chat_builder = ChatPromptBuilder(
            template=[
                ChatMessage.from_system('{{system_prompt}}'),
                ChatMessage.from_user("""Оригинальный документ: {{original}}
Шаблон: {{template_document}}

Запрос юзера: {{question}}"""),
            ],
            required_variables=['system_prompt', 'original', 'template_document'],
        )
        text = (
            (
                (
                    await self.generator.run_async(
                        messages=chat_builder.run(
                            system_prompt=system_prompt,
                            original=original,
                            template_document=template,
                            question=question,
                        )['prompt'],
                    )
                )['replies'][0]
            )
            .text.replace('```json', '')
            .replace('```', '')
        )  # TODO: Refactor

        logger.info('LLM Responded', text=text)
        return StructuredSuggestionsSchema.validate_json(text)


compare_pipeline = ComparePipeline(generator=generator)


@dataclass(slots=True)
class SendMessagePipeline:
    generator: OpenAIChatGenerator
    chat_history: list
    system_prompt: str
    user_message: str

    async def run(self) -> ChatMessage:
        chat_builder = ChatPromptBuilder(
            template=[
                ChatMessage.from_system('{{system_prompt}}'),
                ChatMessage.from_user("""История сообщений:
                    {% for message in history %}
                    {{message.role}}: {{message.content}}
                    {% endfor %}
                    Вопрос: {{question}}"""),
            ],
            required_variables=['system_prompt', 'history', 'question'],
        )

        messages = chat_builder.run(
            system_prompt=self.system_prompt,
            history=self.chat_history,
            question=self.user_message,
        )['prompt']

        response = await self.generator.run_async(messages=messages)
        return response['replies'][0]