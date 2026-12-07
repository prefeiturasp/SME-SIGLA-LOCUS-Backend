"""URLs da API do app core."""

from django.urls import path

from core.api.views import health

urlpatterns = [
    path("health", health, name="health"),
]
