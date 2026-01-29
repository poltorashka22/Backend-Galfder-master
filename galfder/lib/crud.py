from django.db.models import Model
from django.shortcuts import get_object_or_404
from ninja import Router
from ninja import Schema
from ninja.pagination import paginate


def setup_crud_router[TModel: Model](
    router: Router,
    model: type[TModel],
    get_schema: type[Schema],
    create_schema: type[Schema],
    update_schema: type[Schema],
    get_all: bool = True,
    create: bool = True,
    read: bool = True,
    update: bool = True,
    delete: bool = True,
) -> None:
    if get_all:

        @router.get(
            '/', response=list[get_schema], operation_id=f'Get all {model.__name__}'
        )
        @paginate
        def get_all(request) -> list[get_schema]:
            return model.objects.all()

    if create:

        @router.post('/', response=get_schema, operation_id=f'Create {model.__name__}')
        def create(request, payload: create_schema) -> get_schema:
            return model.objects.create(**payload.dict())

    if read:

        @router.get(
            '/{id}/', response=get_schema, operation_id=f'Read {model.__name__}'
        )
        def read(request, id: str) -> get_schema:
            return get_object_or_404(model, id=id)

    if update:

        @router.put(
            '/{id}/', response=get_schema, operation_id=f'Update {model.__name__}'
        )
        def update(request, id: str, payload: update_schema) -> get_schema:
            nonlocal model
            model = get_object_or_404(model, id=id)
            for key, value in payload.items():
                setattr(model, key, value)
            model.save()
            return model

    if delete:

        @router.delete('/{id}/', response=None, operation_id=f'Delete {model.__name__}')
        def delete(request, id: str) -> None:
            nonlocal model
            entity = get_object_or_404(model, id=id)
            entity.delete()
