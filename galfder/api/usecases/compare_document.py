from django.shortcuts import aget_object_or_404

from galfder.api.infra.llm.pipeline import compare_pipeline
from galfder.api.infra.llm.schema import StructuredSuggestionSchema
from galfder.api.models.document import Document
from galfder.api.models.llm_config import LLMConfig
from galfder.api.models.template import Template
from galfder.api.schema import CompareDocumentSchema


async def compare_document_usecase(
    payload: CompareDocumentSchema,
) -> list[StructuredSuggestionSchema]:
    """1. Получаем документ.

    2. Получаем шаблон
    3. Сравниваем документ с шаблоном
    4. Возвращаем сообщение в структурированном виде и документ
    """
    document = await aget_object_or_404(Document, id=payload.document_id)
    template = await aget_object_or_404(Template, id=payload.template_id)
    config: LLMConfig = await LLMConfig.objects.aget()
    response = await compare_pipeline.run(
        system_prompt=config.system_prompt,
        original=document.file.read().decode(),
        template=template.content.read().decode(),
        question=payload.question,
    )

    return response
