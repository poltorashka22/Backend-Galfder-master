from ninja import Router
from uuid import UUID

from galfder.api.infra.llm.schema import StructuredSuggestionSchema
from galfder.api.models.document import Document
from galfder.api.schema import CompareDocumentSchema
from galfder.api.schema import CreateDocumentSchema
from galfder.api.usecases.compare_document import compare_document_usecase
from galfder.api.views.document.schema import DocumentSchema
from galfder.api.views.document.schema import UpdateDocumentSchema
from galfder.lib.crud import setup_crud_router
from galfder.api.schema import CreateChatResponseSchema, CreateChatSchema
from galfder.api.usecases.create_chat import create_chat
from galfder.api.usecases.create_message import create_message
from galfder.api.schema import CreateMessageResponseSchema, CreateMessageSchema
from galfder.api.models.chat import Chat

router = Router()

@router.post("/", response=CreateChatResponseSchema)
async def create_new_chat(request, payload: CreateChatSchema) -> CreateChatResponseSchema:
    return await create_chat(request.user, payload)

@router.post('/{chat_id}/messages', response=CreateMessageResponseSchema)
async def create_chat_message(
    request,
    chat_id: UUID,
    payload: CreateMessageSchema
) -> CreateMessageResponseSchema:
    chat = await Chat.objects.aget(id=chat_id)
    message = await create_message(chat, payload.content)
    return CreateMessageResponseSchema(
        id=message.id,
        content=message.content,
        role=message.role,
        created_at=message.created_at
    )
