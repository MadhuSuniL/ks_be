from django.urls import path
from apps.modes.api.views import (
    ModeListCreateAPIView,
    ModeRetrieveUpdateDestroyAPIView,
    ModeResponseListCreateAPIView,
    ModeResponseRetrieveUpdateDestroyAPIView,
)

urlpatterns = [
    path("", ModeListCreateAPIView.as_view(), name="mode-list"),
    path("<uuid:pk>/", ModeRetrieveUpdateDestroyAPIView.as_view(), name="mode-detail"),
    path("responses/", ModeResponseListCreateAPIView.as_view(), name="mode-response-list"),
    path("responses/<uuid:pk>/", ModeResponseRetrieveUpdateDestroyAPIView.as_view(), name="mode-response-detail"),
]
