"""Testes unitários das views e filtros da API de servidores."""

from datetime import date

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from servidores.constants import (
    ATIVIDADE_AFASTADO,
    ATIVIDADE_REGENCIA,
    READAPTACAO_ATIVIDADE_DOCENTE,
    SITUACAO_FUNCIONAL_AFASTADO,
    SITUACAO_FUNCIONAL_ENCERRADO,
    STATUS_ATIVO,
    STATUS_VACANCIADO,
    TIPO_LAUDO_TEMPORARIO,
    TIPO_VAGA_OCUPADA_DEFINITIVA,
    TIPO_VAGA_OCUPADA_PRECARIA,
)
from servidores.models import Servidor


@pytest.mark.django_db
def test_crud_servidores(api_client: APIClient, payload_ativo: dict) -> None:
    """Testa criação, listagem, detalhe, atualização parcial e exclusão."""
    url_list = reverse("servidores-list")

    resp_create = api_client.post(url_list, payload_ativo, format="json")
    assert resp_create.status_code == status.HTTP_201_CREATED
    assert resp_create.data["status"] == STATUS_ATIVO
    rf = resp_create.data["registro_funcional"]

    resp_list = api_client.get(url_list, {"registro_funcional": rf})
    assert resp_list.status_code == status.HTTP_200_OK
    assert resp_list.data["count"] == 1
    assert resp_list.data["results"][0]["registro_funcional"] == rf

    url_detail = reverse(
        "servidores-detail", kwargs={"registro_funcional": rf}
    )
    resp_get = api_client.get(url_detail)
    assert resp_get.status_code == status.HTTP_200_OK
    assert resp_get.data["nome"] == payload_ativo["nome"]

    resp_patch = api_client.patch(
        url_detail, {"realocado": True}, format="json"
    )
    assert resp_patch.status_code == status.HTTP_200_OK
    assert resp_patch.data["realocado"] is True
    assert resp_patch.data["status"] == STATUS_ATIVO

    resp_delete = api_client.delete(url_detail)
    assert resp_delete.status_code == status.HTTP_204_NO_CONTENT
    assert api_client.get(url_detail).status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_detalhe_servidor_inexistente_retorna_404(
    api_client: APIClient,
) -> None:
    """RF inexistente deve retornar 404."""
    url = reverse(
        "servidores-detail",
        kwargs={"registro_funcional": "0000000"},
    )
    assert api_client.get(url).status_code == status.HTTP_404_NOT_FOUND


def test_opcoes_retorna_todos_os_campos_com_choices(
    api_client: APIClient,
) -> None:
    """Cada campo com choices vem com a lista de value e label."""
    resp = api_client.get(reverse("servidores-opcoes"))

    assert resp.status_code == status.HTTP_200_OK
    assert set(resp.data) == {
        "status",
        "situacao_funcional",
        "atividade",
        "tipo_vaga_ocupada",
        "tipo_lotacao",
        "readaptacao_tipo_laudo",
        "readaptacao_atividade",
    }
    assert resp.data["status"] == [
        {"value": "ATIVO", "label": "Ativo"},
        {"value": "VACANCIADO", "label": "Vacanciado"},
    ]


@pytest.mark.django_db
def test_filtro_por_status(
    api_client: APIClient,
    servidor_ativo: Servidor,
    servidor_vacanciado: Servidor,
) -> None:
    """Listagem filtra por query param status."""
    url = reverse("servidores-list")

    resp_ativos = api_client.get(
        url,
        {
            "status": STATUS_ATIVO,
            "registro_funcional": servidor_ativo.registro_funcional,
        },
    )
    assert resp_ativos.data["count"] == 1
    assert resp_ativos.data["results"][0]["status"] == STATUS_ATIVO

    resp_vacanciados = api_client.get(
        url,
        {
            "status": STATUS_VACANCIADO,
            "registro_funcional": servidor_vacanciado.registro_funcional,
        },
    )
    assert resp_vacanciados.data["count"] == 1
    assert resp_vacanciados.data["results"][0]["status"] == STATUS_VACANCIADO

    resp_cruzado = api_client.get(
        url,
        {
            "status": STATUS_ATIVO,
            "registro_funcional": servidor_vacanciado.registro_funcional,
        },
    )
    assert resp_cruzado.data["count"] == 0


@pytest.mark.django_db
def test_filtros_e_busca_servidores(
    api_client: APIClient, servidor_ativo: Servidor
) -> None:
    """Testa filtros GET, busca textual e ordenação."""
    outro = Servidor.objects.create(
        nome="Ana Paula Costa",
        registro_funcional="8888888",
        cpf="555.666.777-88",
        status=STATUS_ATIVO,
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
    url = reverse("servidores-list")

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

    resp_order = api_client.get(
        url, {"status": STATUS_ATIVO, "ordering": "nome"}
    )
    nomes = [item["nome"] for item in resp_order.data["results"]]
    assert nomes == sorted(nomes)

    resp_laudo = api_client.get(
        url,
        {
            "status": STATUS_ATIVO,
            "registro_funcional": servidor_ativo.registro_funcional,
            "readaptacao_tipo_laudo": TIPO_LAUDO_TEMPORARIO,
            "readaptacao_atividade": READAPTACAO_ATIVIDADE_DOCENTE,
            "tipo_vaga_ocupada": TIPO_VAGA_OCUPADA_DEFINITIVA,
        },
    )
    assert resp_laudo.data["count"] == 1
    assert resp_laudo.data["results"][0]["uuid"] == str(servidor_ativo.uuid)

    resp_vaga = api_client.get(
        url,
        {
            "status": STATUS_ATIVO,
            "registro_funcional": servidor_ativo.registro_funcional,
            "tipo_vaga_ocupada": TIPO_VAGA_OCUPADA_PRECARIA,
        },
    )
    assert resp_vaga.data["count"] == 0


@pytest.mark.django_db
def test_crud_servidor_vacanciado(
    api_client: APIClient, payload_vacanciado: dict
) -> None:
    """Testa CRUD de servidor com status vacanciado na mesma URL."""
    url_list = reverse("servidores-list")

    resp_create = api_client.post(url_list, payload_vacanciado, format="json")
    assert resp_create.status_code == status.HTTP_201_CREATED
    assert resp_create.data["status"] == STATUS_VACANCIADO
    rf = resp_create.data["registro_funcional"]

    url_detail = reverse(
        "servidores-detail", kwargs={"registro_funcional": rf}
    )
    resp_patch = api_client.patch(
        url_detail,
        {"atividade": ATIVIDADE_REGENCIA},
        format="json",
    )
    assert resp_patch.status_code == status.HTTP_200_OK
    assert resp_patch.data["atividade"] == ATIVIDADE_REGENCIA
    assert resp_patch.data["status"] == STATUS_VACANCIADO

    resp_delete = api_client.delete(url_detail)
    assert resp_delete.status_code == status.HTTP_204_NO_CONTENT


@pytest.mark.django_db
def test_filtros_periodo_encerramento(
    api_client: APIClient, servidor_vacanciado: Servidor
) -> None:
    """Testa filtro por intervalo de data_encerramento_vinculo."""
    antigo = Servidor.objects.create(
        nome="Carlos Eduardo Silva",
        registro_funcional="3333333",
        cpf="222.333.444-55",
        status=STATUS_VACANCIADO,
        situacao_funcional=SITUACAO_FUNCIONAL_ENCERRADO,
        data_encerramento_vinculo=date(2024, 1, 10),
    )
    url = reverse("servidores-list")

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


@pytest.mark.django_db
def test_criar_servidor_vacanciado_sem_data_retorna_400(
    api_client: APIClient, payload_vacanciado: dict
) -> None:
    """API rejeita vacanciado sem data_encerramento_vinculo."""
    url = reverse("servidores-list")
    payload = {
        k: v
        for k, v in payload_vacanciado.items()
        if k != "data_encerramento_vinculo"
    }
    resp = api_client.post(url, payload, format="json")
    assert resp.status_code == status.HTTP_400_BAD_REQUEST
    assert "data_encerramento_vinculo" in resp.data


@pytest.mark.django_db
def test_put_atualiza_servidor_completo(
    api_client: APIClient, servidor_ativo: Servidor, payload_ativo: dict
) -> None:
    """PUT atualiza o servidor mantendo o RF."""
    url = reverse(
        "servidores-detail",
        kwargs={"registro_funcional": servidor_ativo.registro_funcional},
    )
    payload = {
        **payload_ativo,
        "nome": "Nome Atualizado Completo",
        "realocado": True,
    }
    resp = api_client.put(url, payload, format="json")
    assert resp.status_code == status.HTTP_200_OK
    assert resp.data["nome"] == "Nome Atualizado Completo"
    assert resp.data["realocado"] is True
