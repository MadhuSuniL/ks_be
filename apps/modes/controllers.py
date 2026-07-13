from typing import Any, Dict
from apps.common.controllers import BaseController
from apps.modes.models import Mode, ModeResponse
from apps.modes.services import ModeService, ModeResponseService
from apps.modes.api.serializers import ModeSerializer, ModeResponseSerializer
from apps.common.pagination import StandardResultsSetPagination
from apps.common.constants import ResponseMessages
from rest_framework import status
from apps.common.helpers import generate_unique_slug


class ModeController(BaseController):
    @classmethod
    def list(cls, request):
        queryset = ModeService.list()
        paginator = StandardResultsSetPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)
        serializer = ModeSerializer(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)

    @classmethod
    def retrieve(cls, pk: str):
        mode = ModeService.get(pk)
        serializer = ModeSerializer(mode)
        return cls.success_response(
            data=serializer.data,
            message=ResponseMessages.SUCCESS.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def create(cls, data: Dict[str, Any]):
        if "slug" not in data or not data["slug"]:
            data["slug"] = generate_unique_slug(Mode, data["title"])
        serializer = ModeSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        mode = ModeService.create(**serializer.validated_data)
        return cls.success_response(
            data=ModeSerializer(mode).data,
            message=ResponseMessages.CREATED.value,
            status_code=status.HTTP_201_CREATED,
        )

    @classmethod
    def update(cls, pk: str, data: Dict[str, Any]):
        mode = ModeService.get(pk)
        serializer = ModeSerializer(mode, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_mode = ModeService.update(mode, **serializer.validated_data)
        return cls.success_response(
            data=ModeSerializer(updated_mode).data,
            message=ResponseMessages.UPDATED.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def delete(cls, pk: str):
        mode = ModeService.get(pk)
        ModeService.delete(mode)
        return cls.success_response(
            message=ResponseMessages.DELETED.value,
            status_code=status.HTTP_204_NO_CONTENT,
        )


class ModeResponseController(BaseController):
    @classmethod
    def list(cls, request):
        queryset = ModeResponseService.list()
        paginator = StandardResultsSetPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)
        serializer = ModeResponseSerializer(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)

    @classmethod
    def retrieve(cls, pk: str):
        mode_response = ModeResponseService.get(pk)
        serializer = ModeResponseSerializer(mode_response)
        return cls.success_response(
            data=serializer.data,
            message=ResponseMessages.SUCCESS.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def create(cls, data: Dict[str, Any]):
        # Calculate the version first
        from apps.topics.models import Topic
        from apps.modes.models import Mode

        topic_id = data.get('topic')
        mode_id = data.get('mode')

        # Calculate next version
        next_version = 1
        try:
            topic = Topic.objects.get(id=topic_id)
            mode = Mode.objects.get(id=mode_id)
            last_response = ModeResponse.objects.filter(
                topic=topic,
                mode=mode
            ).order_by('-version').first()
            if last_response:
                next_version = last_response.version + 1
        except (Topic.DoesNotExist, Mode.DoesNotExist):
            pass  # Let serializer handle validation errors

        # Now add the calculated version to data for validation
        validation_data = data.copy()
        validation_data['version'] = next_version

        serializer = ModeResponseSerializer(data=validation_data)
        serializer.is_valid(raise_exception=True)

        # Now create using service (service will also calculate version, which is fine)
        mode_response = ModeResponseService.create(**serializer.validated_data)
        return cls.success_response(
            data=ModeResponseSerializer(mode_response).data,
            message=ResponseMessages.CREATED.value,
            status_code=status.HTTP_201_CREATED,
        )

    @classmethod
    def update(cls, pk: str, data: Dict[str, Any]):
        mode_response = ModeResponseService.get(pk)
        serializer = ModeResponseSerializer(mode_response, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_mode_response = ModeResponseService.update(mode_response, **serializer.validated_data)
        return cls.success_response(
            data=ModeResponseSerializer(updated_mode_response).data,
            message=ResponseMessages.UPDATED.value,
            status_code=status.HTTP_200_OK,
        )

    @classmethod
    def delete(cls, pk: str):
        mode_response = ModeResponseService.get(pk)
        ModeResponseService.delete(mode_response)
        return cls.success_response(
            message=ResponseMessages.DELETED.value,
            status_code=status.HTTP_204_NO_CONTENT,
        )
