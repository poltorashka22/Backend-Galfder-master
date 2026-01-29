from uuid import UUID

from pydantic import BaseModel
from pydantic import TypeAdapter
from datetime import datetime



class AttachmentSchema(BaseModel):
    id: UUID
    filename: str
    content: str


class MessageSchema(BaseModel):
    id: UUID
    content: str
    role: str
    created_at: datetime
    chat_id: UUID


class SuggestionLocationSchema(BaseModel):
    page: int
    line: int


class StructuredSuggestionSchema(BaseModel):
    original: str
    suggestion: str
    reason: str
    location: SuggestionLocationSchema


StructuredSuggestionsSchema = TypeAdapter(list[StructuredSuggestionSchema])
