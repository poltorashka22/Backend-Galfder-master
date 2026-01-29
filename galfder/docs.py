from ninja import NinjaAPI
from ninja.openapi.docs import Swagger
from ninja.types import DictStrAny


class CustomSwagger(Swagger):
    def get_openapi_url(self, api: 'NinjaAPI', path_params: DictStrAny) -> str:
        return '/openapi.json'
