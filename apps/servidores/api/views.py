"""ViewSets da API de servidores."""

from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from servidores.filters import ServidorFilterSet
from servidores.models import Servidor
from servidores.serializers import (
    HistoricoAtualizacaoSerializer,
    ServidorSerializer,
)
from core.utils import CustomPagination

@extend_schema(tags=["Servidores"])
class ServidorViewSet(viewsets.ModelViewSet):
    """CRUD unificado de servidores (ativos e vacanciados)."""

    queryset = Servidor.objects.all()
    serializer_class = ServidorSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ServidorFilterSet
    search_fields = ["nome", "registro_funcional", "cpf", "cargo_atual"]
    pagination_class = CustomPagination
    ordering_fields = [
        "nome",
        "registro_funcional",
        "cargo_atual",
        "status",
        "data_encerramento_vinculo",
        "criado_em",
    ]
    ordering = ["nome"]
    lookup_field = "registro_funcional"

    @extend_schema(
        request=HistoricoAtualizacaoSerializer,
        responses={200: HistoricoAtualizacaoSerializer(many=True)},
    )
    @action(
        detail=True,
        methods=["get", "post"],
        url_path="historico-atualizacoes",
    )
    def historico_atualizacoes(
        self, request: Request, registro_funcional: str | None = None
    ) -> Response:
        """Lista ou cria históricos do servidor identificado pelo RF."""
        servidor = self.get_object()
        if request.method.lower() == "get":
            queryset = servidor.historicos_atualizacao.all()
            serializer = HistoricoAtualizacaoSerializer(queryset, many=True)
            return Response(serializer.data)

        serializer = HistoricoAtualizacaoSerializer(
            data=request.data,
            context={"servidor": servidor},
        )
        serializer.is_valid(raise_exception=True)
        historico = serializer.save()
        return Response(
            HistoricoAtualizacaoSerializer(historico).data,
            status=status.HTTP_201_CREATED,
        )
