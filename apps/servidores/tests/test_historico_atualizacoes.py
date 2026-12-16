"""Testes da API de histórico de atualizações."""

from datetime import date

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from servidores.constants import STATUS_ATIVO, STATUS_VACANCIADO
from servidores.models import HistoricoAtualizacao, Servidor


def _url_historico(registro_funcional: str) -> str:
    return reverse(
        "servidores-historico-atualizacoes",
        kwargs={"registro_funcional": registro_funcional},
    )


@pytest.mark.django_db
def test_criar_e_listar_historico_do_servidor(
    api_client: APIClient, servidor_ativo: Servidor
) -> None:
    """POST e GET de histórico vinculados ao RF do servidor."""
    url = _url_historico(servidor_ativo.registro_funcional)
    payload = {
        "motivo": "Atualização cadastral",
        "data_documento": "2026-01-10",
        "documento": "Documento de referência XYZ",
    }

    resp_create = api_client.post(url, payload, format="json")
    assert resp_create.status_code == status.HTTP_201_CREATED
    assert resp_create.data["motivo"] == payload["motivo"]
    assert resp_create.data["servidor_registro_funcional"] == (
        servidor_ativo.registro_funcional
    )
    assert resp_create.data["servidor_status"] == STATUS_ATIVO

    resp_list = api_client.get(url)
    assert resp_list.status_code == status.HTTP_200_OK
    assert len(resp_list.data) == 1
    assert resp_list.data[0]["uuid"] == resp_create.data["uuid"]


@pytest.mark.django_db
def test_criar_historico_exige_campos(
    api_client: APIClient, servidor_ativo: Servidor
) -> None:
    """Serializer rejeita payload incompleto."""
    url = _url_historico(servidor_ativo.registro_funcional)
    resp = api_client.post(url, {}, format="json")
    assert resp.status_code == status.HTTP_400_BAD_REQUEST
    assert "motivo" in resp.data
    assert "data_documento" in resp.data
    assert "documento" in resp.data


@pytest.mark.django_db
def test_historico_servidor_inexistente_retorna_404(
    api_client: APIClient,
) -> None:
    """RF inexistente na URL retorna 404."""
    url = _url_historico("0000000")
    resp = api_client.get(url)
    assert resp.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_listar_historico_somente_do_servidor(
    api_client: APIClient,
    servidor_ativo: Servidor,
    servidor_vacanciado: Servidor,
) -> None:
    """GET retorna apenas históricos do RF informado na URL."""
    HistoricoAtualizacao.objects.create(
        servidor=servidor_ativo,
        motivo="Histórico ativo",
        data_documento=date(2026, 1, 1),
        documento="doc ativo",
    )
    HistoricoAtualizacao.objects.create(
        servidor=servidor_vacanciado,
        motivo="Histórico vacanciado",
        data_documento=date(2026, 2, 1),
        documento="doc vacanciado",
    )

    resp = api_client.get(_url_historico(servidor_ativo.registro_funcional))
    assert resp.status_code == status.HTTP_200_OK
    assert len(resp.data) == 1
    assert resp.data[0]["motivo"] == "Histórico ativo"
    assert resp.data[0]["servidor_registro_funcional"] == (
        servidor_ativo.registro_funcional
    )


@pytest.mark.django_db
def test_criar_historico_para_vacanciado(
    api_client: APIClient, servidor_vacanciado: Servidor
) -> None:
    """POST cria histórico também para servidor vacanciado."""
    url = _url_historico(servidor_vacanciado.registro_funcional)
    resp = api_client.post(
        url,
        {
            "motivo": "Encerramento documentado",
            "data_documento": "2026-02-20",
            "documento": "Portaria 45/2026",
        },
        format="json",
    )
    assert resp.status_code == status.HTTP_201_CREATED
    assert resp.data["servidor_registro_funcional"] == (
        servidor_vacanciado.registro_funcional
    )
    assert resp.data["servidor_status"] == STATUS_VACANCIADO
