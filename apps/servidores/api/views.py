"""ViewSets da API de servidores."""

from core.utils import CustomPagination
from django.db import transaction
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from servidores.constants import STATUS_ATIVO
from servidores.filters import ServidorFilterSet
from servidores.models import HistoricoStatus, Servidor
from servidores.serializers import (
    HistoricoAtualizacaoSerializer,
    ServidorSerializer,
)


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

    @extend_schema(responses={200: OpenApiTypes.OBJECT})
    @action(detail=False, methods=["get"])
    def opcoes(self, request: Request) -> Response:
        """Lista as opções dos campos do servidor que têm choices."""
        return Response(
            {
                campo.name: [
                    {"value": valor, "label": rotulo}
                    for valor, rotulo in campo.choices
                ]
                for campo in Servidor._meta.fields
                if campo.choices
            }
        )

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

    @extend_schema(request=None, responses={200: ServidorSerializer})
    @action(detail=True, methods=["post"], url_path="reativar")
    def reativar(
        self, request: Request, registro_funcional: str | None = None
    ) -> Response:
        """Reativa o servidor e registra histórico de status ATIVO."""
        servidor = self.get_object()
        if servidor.status == STATUS_ATIVO:
            return Response(
                {"detail": "Servidor já está ativo."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        with transaction.atomic():
            servidor.status = STATUS_ATIVO
            servidor.data_encerramento_vinculo = None
            servidor.save()
            HistoricoStatus.objects.create(
                servidor=servidor,
                status=STATUS_ATIVO,
                data=timezone.now(),
            )

        return Response(ServidorSerializer(servidor).data)
