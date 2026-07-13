from django.db import models

from apps.common.models import AbstractModel


class Notebook(AbstractModel):
    title = models.CharField(
        max_length=255,
    )

    description = models.TextField(
        blank=True,
    )

    class Meta:
        db_table = "notebooks"
        ordering = ['-created_at']

    def __str__(self):
        return self.title