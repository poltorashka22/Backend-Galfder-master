from ninja import Schema
from ninja import UploadedFile
from ninja.orm import create_schema

from galfder.api.models.document import Document

DocumentSchema = create_schema(Document, depth=0)


class UpdateDocumentSchema(Schema):
    name: str | None = None
    file: UploadedFile | None = None
