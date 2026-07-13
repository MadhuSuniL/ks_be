from django.db import models

from apps.common.models import AbstractModel
from apps.topics.models import Topic


class Mode(AbstractModel):
    title = models.CharField(
        max_length=255,
        unique=True,
    )

    slug = models.SlugField(
        unique=True,
    )

    description = models.TextField(
        blank=True,
    )

    continue_prompt = models.TextField()

    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    class Meta:
        db_table = "modes"
        ordering = ['title']

    def __str__(self):
        return self.title
    

class ModeResponse(AbstractModel):
    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
        related_name="mode_responses",
    )

    mode = models.ForeignKey(
        Mode,
        on_delete=models.CASCADE,
        related_name="responses",
    )

    response = models.TextField()

    version = models.PositiveIntegerField(
        default=1,
    )

    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    class Meta:
        db_table = "mode_responses"
        ordering = ["-version"]
        constraints = [
            models.UniqueConstraint(
                fields=["topic", "mode", "version"],
                name="unique_topic_mode_version",
            )
        ]

    def __str__(self):
        return f"{self.topic.title} - {self.mode.title} (v{self.version})"