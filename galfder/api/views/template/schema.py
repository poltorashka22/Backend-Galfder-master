from ninja import FilterSchema
from ninja import Schema
from ninja.orm import create_schema

from galfder.api.models.template import Template

TemplateSchema = create_schema(Template, depth=0)


class TemplateFilterSchema(FilterSchema):
    name: str | None = None
    content: str | None = None


class CreateTemplateSchema(Schema):
    name: str


class UpdateTemplateSchema(Schema):
    name: str
    content: str
