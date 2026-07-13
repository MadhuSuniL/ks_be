from rest_framework import serializers
from apps.modes.models import Mode, ModeResponse


class ModeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mode
        fields = [
            "id",
            "title",
            "slug",
            "description",
            "continue_prompt",
            "metadata",
            "created_at",
            "updated_at",
            "is_active",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class ModeResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModeResponse
        fields = [
            "id",
            "topic",
            "mode",
            "response",
            "version",
            "metadata",
            "created_at",
            "updated_at",
            "is_active",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]  # Don't make version read-only here, we set it manually
