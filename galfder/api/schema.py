from ninja import Schema
from ninja.files import UploadedFile
from pydantic import BaseModel
from datetime import datetime

from uuid import UUID

class CompareDocumentSchema(Schema):
    document_id: str
    template_id: str
    question: str | None = None


class CreateDocumentSchema(Schema):
    name: str
    file: UploadedFile

    question: str


class CreateDocumentResponseSchema(BaseModel):
    chat_id: str
    document_id: str

    response: str

class ChatSchema(BaseModel):
    id: UUID
    name: str
    created_at: datetime

class SendMessageSchema(BaseModel):
    content: str

class SendMessageResponseSchema(BaseModel):
    id: UUID
    content: str
    role: str
    created_at: datetime
    chat_id: UUID

class CreateChatSchema(SendMessageSchema):
    name: str
class CreateChatResponseSchema(SendMessageResponseSchema):
    chat: ChatSchema

class CreateMessageSchema(BaseModel):
    content: str

class CreateMessageResponseSchema(BaseModel):
    id: UUID
    content: str
    role: str
    created_at: datetime