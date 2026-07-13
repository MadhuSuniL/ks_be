from typing import Any, Dict
from apps.common.controllers import BaseController
from apps.notebooks.models import Notebook
from apps.notebooks.services import NotebookService
from apps.notebooks.api.serializers import NotebookSerializer
from apps.common.pagination import StandardResultsSetPagination
from apps.common.constants import ResponseMessages
from rest_framework import status


class NotebookController(BaseController):
    @classmethod
    def list(cls, request):
        queryset = NotebookService.list()
        paginator = StandardResultsSetPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)
        serializer = NotebookSerializer(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)

    @classmethod
    def retrieve(cls, pk: str):
        notebook = NotebookService.get(pk)
        serializer = NotebookSerializer(notebook)
        return cls.success_response(
            data=serializer.data,
            message=ResponseMessages.SUCCESS.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def create(cls, data: Dict[str, Any]):
        serializer = NotebookSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        notebook = NotebookService.create(**serializer.validated_data)
        return cls.success_response(
            data=NotebookSerializer(notebook).data,
            message=ResponseMessages.CREATED.value,
            status_code=status.HTTP_201_CREATED,
        )

    @classmethod
    def update(cls, pk: str, data: Dict[str, Any]):
        notebook = NotebookService.get(pk)
        serializer = NotebookSerializer(notebook, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_notebook = NotebookService.update(notebook, **serializer.validated_data)
        return cls.success_response(
            data=NotebookSerializer(updated_notebook).data,
            message=ResponseMessages.UPDATED.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def delete(cls, pk: str):
        notebook = NotebookService.get(pk)
        NotebookService.delete(notebook)
        return cls.success_response(
            message=ResponseMessages.DELETED.value,
            status_code=status.HTTP_204_NO_CONTENT,
        )
