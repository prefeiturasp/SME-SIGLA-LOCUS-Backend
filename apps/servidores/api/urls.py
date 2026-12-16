"""URLs da API de servidores."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter
from servidores.api.views import ServidorViewSet

router = DefaultRouter()
router.register(r"servidores", ServidorViewSet, basename="servidores")

urlpatterns = [
    path("", include(router.urls)),
]
