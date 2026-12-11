"""ViewSets da API de servidores."""

from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import AllowAny
from servidores.filters import (
    ServidorAtivoFilterSet,
    ServidorVacanciadoFilterSet,
)
from servidores.models import ServidorAtivo, ServidorVacanciado
from servidores.serializers import (
    ServidorAtivoSerializer,
    ServidorVacanciadoSerializer,
)


@extend_schema(tags=["Servidores ativos"])
class ServidorAtivoViewSet(viewsets.ModelViewSet):
    """CRUD e listagem de servidores ativos."""

    queryset = ServidorAtivo.objects.all()
    serializer_class = ServidorAtivoSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ServidorAtivoFilterSet
    search_fields = ["nome", "registro_funcional", "cpf", "cargo_atual"]
    ordering_fields = [
        "nome",
        "registro_funcional",
        "cargo_atual",
        "criado_em",
    ]
    ordering = ["nome"]
    lookup_field = "registro_funcional"


@extend_schema(tags=["Servidores vacanciados"])
class ServidorVacanciadoViewSet(viewsets.ModelViewSet):
    """CRUD e listagem de servidores vacanciados."""

    queryset = ServidorVacanciado.objects.all()
    serializer_class = ServidorVacanciadoSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ServidorVacanciadoFilterSet
    search_fields = ["nome", "registro_funcional", "cpf", "cargo_atual"]
    ordering_fields = [
        "nome",
        "registro_funcional",
        "cargo_atual",
        "data_encerramento_vinculo",
        "criado_em",
    ]
    ordering = ["nome"]
    lookup_field = "registro_funcional"
