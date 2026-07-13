from django.urls import path
from apps.notebooks.api.views import (
    NotebookListCreateAPIView,
    NotebookRetrieveUpdateDestroyAPIView,
)

urlpatterns = [
    path("", NotebookListCreateAPIView.as_view(), name="notebook-list"),
    path("<uuid:pk>/", NotebookRetrieveUpdateDestroyAPIView.as_view(), name="notebook-detail"),
]
