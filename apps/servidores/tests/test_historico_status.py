"""Testes do histórico de status e da reativação de servidores."""

from datetime import date, datetime

import pytest
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient
from servidores.constants import STATUS_ATIVO, STATUS_VACANCIADO
from servidores.models import HistoricoStatus, Servidor


@pytest.mark.django_db
def test_historico_status_str(servidor_ativo: Servidor) -> None:
    """Verifica __str__ do histórico de status."""
    historico = HistoricoStatus.objects.create(
        servidor=servidor_ativo,
        status=STATUS_ATIVO,
        data=timezone.now(),
    )
    assert servidor_ativo.registro_funcional in str(historico)
    assert STATUS_ATIVO in str(historico)


def test_datetime_de_data_converte_date() -> None:
    """Converte date de encerramento em datetime timezone-aware."""
    resultado = HistoricoStatus.datetime_de_data(date(2026, 3, 10))
    assert resultado.date() == date(2026, 3, 10)
    assert timezone.is_aware(resultado)


def test_datetime_de_data_torna_datetime_naive_aware() -> None:
    """Datetime naive vira aware."""
    resultado = HistoricoStatus.datetime_de_data(datetime(2026, 3, 10, 8, 0))
    assert timezone.is_aware(resultado)


def test_datetime_de_data_preserva_datetime_aware() -> None:
    """Datetime já aware é devolvido sem alteração."""
    original = timezone.now()
    assert HistoricoStatus.datetime_de_data(original) is original


@pytest.mark.django_db
def test_patch_com_data_encerramento_cria_historico_vacanciado(
    api_client: APIClient, servidor_ativo: Servidor
) -> None:
    """PATCH com data_encerramento_vinculo vacancia e grava histórico."""
    url = reverse(
        "servidores-detail",
        kwargs={"registro_funcional": servidor_ativo.registro_funcional},
    )
    resp = api_client.patch(
        url,
        {"data_encerramento_vinculo": "2026-04-01"},
        format="json",
    )
    assert resp.status_code == status.HTTP_200_OK
    assert resp.data["status"] == STATUS_VACANCIADO

    servidor_ativo.refresh_from_db()
    historico = servidor_ativo.historicos_status.get()
    assert historico.status == STATUS_VACANCIADO
    assert historico.data.date() == date(2026, 4, 1)


@pytest.mark.django_db
def test_patch_sem_data_encerramento_nao_cria_historico_status(
    api_client: APIClient, servidor_ativo: Servidor
) -> None:
    """PATCH sem data de encerramento não grava histórico de status."""
    url = reverse(
        "servidores-detail",
        kwargs={"registro_funcional": servidor_ativo.registro_funcional},
    )
    resp = api_client.patch(url, {"realocado": True}, format="json")
    assert resp.status_code == status.HTTP_200_OK
    assert servidor_ativo.historicos_status.count() == 0


@pytest.mark.django_db
def test_reativar_servidor_vacanciado(
    api_client: APIClient, servidor_vacanciado: Servidor
) -> None:
    """POST reativar volta o servidor para ATIVO e grava histórico."""
    url = reverse(
        "servidores-reativar",
        kwargs={"registro_funcional": servidor_vacanciado.registro_funcional},
    )
    resp = api_client.post(url, format="json")
    assert resp.status_code == status.HTTP_200_OK
    assert resp.data["status"] == STATUS_ATIVO
    assert resp.data["data_encerramento_vinculo"] is None

    servidor_vacanciado.refresh_from_db()
    assert servidor_vacanciado.status == STATUS_ATIVO
    assert servidor_vacanciado.data_encerramento_vinculo is None
    historico = servidor_vacanciado.historicos_status.get()
    assert historico.status == STATUS_ATIVO
    assert historico.data is not None


@pytest.mark.django_db
def test_reativar_servidor_ja_ativo_retorna_400(
    api_client: APIClient, servidor_ativo: Servidor
) -> None:
    """Reativar servidor já ativo retorna 400."""
    url = reverse(
        "servidores-reativar",
        kwargs={"registro_funcional": servidor_ativo.registro_funcional},
    )
    resp = api_client.post(url, format="json")
    assert resp.status_code == status.HTTP_400_BAD_REQUEST
    assert "ativo" in resp.data["detail"].lower()


@pytest.mark.django_db
def test_reativar_servidor_inexistente_retorna_404(
    api_client: APIClient,
) -> None:
    """Reativar RF inexistente retorna 404."""
    url = reverse(
        "servidores-reativar",
        kwargs={"registro_funcional": "0000000"},
    )
    resp = api_client.post(url, format="json")
    assert resp.status_code == status.HTTP_404_NOT_FOUND
