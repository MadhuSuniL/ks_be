from typing import Any, Dict
from apps.common.controllers import BaseController
from apps.topics.models import Topic
from apps.topics.services import TopicService
from apps.topics.api.serializers import TopicSerializer
from apps.common.pagination import StandardResultsSetPagination
from apps.common.constants import ResponseMessages
from rest_framework import status


class TopicController(BaseController):
    @classmethod
    def list(cls, request):
        queryset = TopicService.list()
        paginator = StandardResultsSetPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)
        serializer = TopicSerializer(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)

    @classmethod
    def retrieve(cls, pk: str):
        topic = TopicService.get(pk)
        serializer = TopicSerializer(topic)
        return cls.success_response(
            data=serializer.data,
            message=ResponseMessages.SUCCESS.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def create(cls, data: Dict[str, Any]):
        serializer = TopicSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        topic = TopicService.create(**serializer.validated_data)
        return cls.success_response(
            data=TopicSerializer(topic).data,
            message=ResponseMessages.CREATED.value,
            status_code=status.HTTP_201_CREATED,
        )

    @classmethod
    def update(cls, pk: str, data: Dict[str, Any]):
        topic = TopicService.get(pk)
        serializer = TopicSerializer(topic, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_topic = TopicService.update(topic, **serializer.validated_data)
        return cls.success_response(
            data=TopicSerializer(updated_topic).data,
            message=ResponseMessages.UPDATED.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def delete(cls, pk: str):
        topic = TopicService.get(pk)
        TopicService.delete(topic)
        return cls.success_response(
            message=ResponseMessages.DELETED.value,
            status_code=status.HTTP_204_NO_CONTENT,
        )
