from django.urls import path
from apps.topics.api.views import (
    TopicListCreateAPIView,
    TopicRetrieveUpdateDestroyAPIView,
)

urlpatterns = [
    path("", TopicListCreateAPIView.as_view(), name="topic-list"),
    path("<uuid:pk>/", TopicRetrieveUpdateDestroyAPIView.as_view(), name="topic-detail"),
]
