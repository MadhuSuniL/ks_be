from uuid import uuid4

from django.db import models


class BaseModel(models.Model):
    """
    Base model with UUID primary key.
    """

    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False,
    )

    class Meta:
        abstract = True


class TimeStampedModel(models.Model):
    """
    Adds created and updated timestamps.
    """

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        abstract = True


class IsActiveModel(models.Model):
    """
    Adds active/inactive state.
    """

    is_active = models.BooleanField(
        default=True,
    )

    class Meta:
        abstract = True


class AbstractModel(
    BaseModel,
    TimeStampedModel,
    IsActiveModel,
):
    """
    Common abstract model used throughout the project.
    """

    class Meta:
        abstract = True