from ninja import Router

from galfder.api.infra.llm.schema import StructuredSuggestionSchema
from galfder.api.models.document import Document
from galfder.api.schema import CompareDocumentSchema
from galfder.api.schema import CreateDocumentSchema
from galfder.api.usecases.compare_document import compare_document_usecase
from galfder.api.views.document.schema import DocumentSchema
from galfder.api.views.document.schema import UpdateDocumentSchema
from galfder.lib.crud import setup_crud_router

router = Router()

setup_crud_router(
    router,
    Document,
    get_schema=DocumentSchema,
    create_schema=CreateDocumentSchema,
    update_schema=UpdateDocumentSchema,
    create=False,
)


@router.post(
    '/compare',
    response=list[StructuredSuggestionSchema],
    operation_id='Compare documents',
)
async def compare_document(
    request, payload: CompareDocumentSchema
) -> list[StructuredSuggestionSchema]:
    return await compare_document_usecase(payload=payload)
