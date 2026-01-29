from django.http.request import HttpRequest
from django.http.response import HttpResponse
from ninja import NinjaAPI
from ninja.openapi.docs import DocsBase
from ninja.openapi.schema import OpenAPISchema

from galfder.docs import CustomSwagger

from .document.api import router as document_router
from .template.api import router as template_router

api = NinjaAPI(
    docs_url=None,
    openapi_url=None,
    docs=CustomSwagger(),
    servers=[
        {'url': 'http://backend.local', 'description': 'Local development server'}
    ],
)


@api.get('/docs/', auth=None, url_name='openapi-view', include_in_schema=False)
def openapi_view(request: HttpRequest) -> HttpResponse:
    docs: DocsBase = api.docs
    return docs.render_page(request, api)


@api.get(
    '/docs/openapi.json', auth=None, url_name='openapi-json', include_in_schema=False
)
def openapi_json(request: HttpRequest) -> OpenAPISchema:
    return api.get_openapi_schema()


api.add_router('/template', template_router, tags=['Template'])
api.add_router('/document', document_router, tags=['Document'])
