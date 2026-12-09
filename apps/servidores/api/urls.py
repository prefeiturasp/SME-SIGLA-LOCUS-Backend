"""URLs da API de servidores."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter
from servidores.api.views import (
    ServidorAtivoViewSet,
    ServidorVacanciadoViewSet,
)

router = DefaultRouter()
router.register(
    r"servidores-ativos",
    ServidorAtivoViewSet,
    basename="servidores-ativos",
)
router.register(
    r"servidores-vacanciados",
    ServidorVacanciadoViewSet,
    basename="servidores-vacanciados",
)

urlpatterns = [
    path("", include(router.urls)),
]
