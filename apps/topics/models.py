from django.db import models

from apps.common.models import AbstractModel
from apps.notebooks.models import Notebook


class Topic(AbstractModel):
    notebook = models.ForeignKey(
        Notebook,
        on_delete=models.CASCADE,
        related_name="topics",
    )

    user_query = models.TextField()

    title = models.CharField(
        max_length=255,
    )

    summary = models.TextField(
        blank=True,
    )

    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    class Meta:
        db_table = "topics"
        ordering = ['-created_at']

    def __str__(self):
        return self.title