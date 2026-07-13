from typing import Any, Dict, List, Optional
from django.db import models
from apps.common.exceptions import ResourceNotFoundException


class BaseService:
    """
    Base service class with common CRUD operations.
    """

    model = None

    @classmethod
    def create(cls, **kwargs) -> Any:
        return cls.model.objects.create(**kwargs)

    @classmethod
    def update(cls, instance: models.Model, **kwargs) -> Any:
        for field, value in kwargs.items():
            setattr(instance, field, value)
        instance.save()
        return instance

    @classmethod
    def delete(cls, instance: models.Model) -> None:
        instance.delete()

    @classmethod
    def get(cls, pk: str) -> Any:
        try:
            return cls.model.objects.get(pk=pk)
        except cls.model.DoesNotExist:
            raise ResourceNotFoundException

    @classmethod
    def list(cls, **filters) -> List[Any]:
        queryset = cls.model.objects.all()
        if filters:
            queryset = queryset.filter(**filters)
        return queryset

    @classmethod
    def exists(cls, **filters) -> bool:
        return cls.model.objects.filter(**filters).exists()
