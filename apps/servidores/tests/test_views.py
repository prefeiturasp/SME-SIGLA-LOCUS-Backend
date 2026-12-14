"""Testes unitários das views e filtros da API de servidores."""

from datetime import date

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from servidores.constants import (
    ATIVIDADE_AFASTADO,
    ATIVIDADE_REGENCIA,
    SITUACAO_FUNCIONAL_AFASTADO,
    SITUACAO_FUNCIONAL_ENCERRADO,
)
from servidores.models import ServidorAtivo, ServidorVacanciado


@pytest.mark.django_db
def test_crud_servidores_ativos(
    api_client: APIClient, payload_ativo: dict
) -> None:
    """Testa criação, listagem, detalhe, atualização parcial e exclusão."""
    url_list = reverse("servidores-ativos-list")

    resp_create = api_client.post(url_list, payload_ativo, format="json")
    assert resp_create.status_code == status.HTTP_201_CREATED
    rf = resp_create.data["registro_funcional"]

    resp_list = api_client.get(url_list, {"registro_funcional": rf})
    assert resp_list.status_code == status.HTTP_200_OK
    assert resp_list.data["count"] == 1
    assert resp_list.data["results"][0]["registro_funcional"] == rf

    url_detail = reverse(
        "servidores-ativos-detail", kwargs={"registro_funcional": rf}
    )
    resp_get = api_client.get(url_detail)
    assert resp_get.status_code == status.HTTP_200_OK
    assert resp_get.data["nome"] == payload_ativo["nome"]

    resp_patch = api_client.patch(
        url_detail, {"realocado": True}, format="json"
    )
    assert resp_patch.status_code == status.HTTP_200_OK
    assert resp_patch.data["realocado"] is True

    resp_delete = api_client.delete(url_detail)
    assert resp_delete.status_code == status.HTTP_204_NO_CONTENT
    assert api_client.get(url_detail).status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_detalhe_servidor_ativo_inexistente_retorna_404(
    api_client: APIClient,
) -> None:
    """RF inexistente deve retornar 404."""
    url = reverse(
        "servidores-ativos-detail",
        kwargs={"registro_funcional": "0000000"},
    )
    assert api_client.get(url).status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_filtros_e_busca_servidores_ativos(
    api_client: APIClient, servidor_ativo: ServidorAtivo
) -> None:
    """Testa filtros GET, busca textual e ordenação em servidores ativos."""
    outro = ServidorAtivo.objects.create(
        nome="Ana Paula Costa",
        registro_funcional="8888888",
        cpf="555.666.777-88",
        cargo_atual="Coordenador Pedagógico",
        codigo_cargo="2002",
        situacao_funcional=SITUACAO_FUNCIONAL_AFASTADO,
        atividade=ATIVIDADE_AFASTADO,
        lotacao_codigo_eol="400034",
        lotacao_dre="DRE Capela do Socorro",
        realocado=True,
        liminar=True,
        remocao=True,
    )
    url = reverse("servidores-ativos-list")

    resp_nome = api_client.get(url, {"nome": "ana paula"})
    assert resp_nome.data["count"] == 1
    assert resp_nome.data["results"][0]["uuid"] == str(outro.uuid)

    resp_rf = api_client.get(url, {"registro_funcional": "1234567"})
    assert resp_rf.data["count"] == 1
    assert resp_rf.data["results"][0]["uuid"] == str(servidor_ativo.uuid)

    resp_bool = api_client.get(
        url,
        {
            "registro_funcional": "8888888",
            "realocado": "true",
            "liminar": "true",
        },
    )
    assert resp_bool.data["count"] == 1
    assert resp_bool.data["results"][0]["uuid"] == str(outro.uuid)

    resp_search = api_client.get(url, {"search": "555.666.777-88"})
    assert resp_search.data["count"] == 1
    assert resp_search.data["results"][0]["uuid"] == str(outro.uuid)

    resp_order = api_client.get(url, {"ordering": "nome"})
    nomes = [item["nome"] for item in resp_order.data["results"]]
    assert nomes == sorted(nomes)


@pytest.mark.django_db
def test_crud_servidores_vacanciados(
    api_client: APIClient, payload_vacanciado: dict
) -> None:
    """Testa CRUD completo de servidores vacanciados."""
    url_list = reverse("servidores-vacanciados-list")

    resp_create = api_client.post(url_list, payload_vacanciado, format="json")
    assert resp_create.status_code == status.HTTP_201_CREATED
    rf = resp_create.data["registro_funcional"]

    url_detail = reverse(
        "servidores-vacanciados-detail", kwargs={"registro_funcional": rf}
    )
    resp_patch = api_client.patch(
        url_detail,
        {"atividade": ATIVIDADE_REGENCIA},
        format="json",
    )
    assert resp_patch.status_code == status.HTTP_200_OK
    assert resp_patch.data["atividade"] == ATIVIDADE_REGENCIA

    resp_delete = api_client.delete(url_detail)
    assert resp_delete.status_code == status.HTTP_204_NO_CONTENT


@pytest.mark.django_db
def test_filtros_periodo_encerramento_vacanciados(
    api_client: APIClient, servidor_vacanciado: ServidorVacanciado
) -> None:
    """Testa filtro por intervalo de data_encerramento_vinculo."""
    antigo = ServidorVacanciado.objects.create(
        nome="Carlos Eduardo Silva",
        registro_funcional="3333333",
        cpf="222.333.444-55",
        situacao_funcional=SITUACAO_FUNCIONAL_ENCERRADO,
        data_encerramento_vinculo=date(2024, 1, 10),
    )
    url = reverse("servidores-vacanciados-list")

    resp_inicio = api_client.get(
        url,
        {
            "registro_funcional": servidor_vacanciado.registro_funcional,
            "data_encerramento_vinculo_inicio": "2025-01-01",
        },
    )
    assert resp_inicio.data["count"] == 1
    assert resp_inicio.data["results"][0]["uuid"] == str(
        servidor_vacanciado.uuid
    )

    resp_fim = api_client.get(
        url,
        {
            "registro_funcional": antigo.registro_funcional,
            "data_encerramento_vinculo_fim": "2024-12-31",
        },
    )
    assert resp_fim.data["count"] == 1
    assert resp_fim.data["results"][0]["uuid"] == str(antigo.uuid)
