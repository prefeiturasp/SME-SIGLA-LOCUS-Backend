"""URLs da API do app core."""

from core.api.views import health
from django.urls import path

urlpatterns = [
    path("health", health, name="health"),
]
