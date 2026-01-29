from ninja import File
from ninja import Router
from ninja import UploadedFile

from galfder.api.models.template import Template
from galfder.api.views.template.schema import CreateTemplateSchema
from galfder.api.views.template.schema import TemplateSchema
from galfder.api.views.template.schema import UpdateTemplateSchema
from galfder.lib.crud import setup_crud_router

router = Router()

setup_crud_router(
    router,
    Template,
    get_schema=TemplateSchema,
    create_schema=CreateTemplateSchema,
    update_schema=UpdateTemplateSchema,
    create=False,
)


@router.post('/', response=TemplateSchema, operation_id='Create template')
async def create_template(
    request, payload: CreateTemplateSchema, file: UploadedFile = File()
) -> Template:
    return await Template.objects.acreate(name=payload.name, content=file)
