"""Views da API do app core."""

from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response


@extend_schema(
    tags=["Health"],
    summary="Health check",
    description="Retorna status 200 quando o serviço está disponível.",
    responses={
        200: {
            "type": "object",
            "properties": {"status": {"type": "string"}},
        }
    },
)
@api_view(["GET"])
@permission_classes([AllowAny])
def health(request: Request) -> Response:
    """Retorne uma resposta simples de verificação de saúde."""
    return Response({"status": "ok"}, status=200)
