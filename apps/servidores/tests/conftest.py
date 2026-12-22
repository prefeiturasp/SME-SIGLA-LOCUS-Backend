"""Fixtures para testes do app servidores."""

from datetime import date

import pytest
from rest_framework.test import APIClient
from servidores.constants import (
    ATIVIDADE_PAP,
    ATIVIDADE_REGENCIA,
    READAPTACAO_ATIVIDADE_DOCENTE,
    SITUACAO_FUNCIONAL_ATIVO,
    SITUACAO_FUNCIONAL_ENCERRADO,
    STATUS_ATIVO,
    STATUS_VACANCIADO,
    TIPO_LAUDO_TEMPORARIO,
    TIPO_LOTACAO_DEFINITIVA,
    TIPO_VAGA_OCUPADA_DEFINITIVA,
)
from servidores.models import Servidor


@pytest.fixture
def api_client() -> APIClient:
    """Retorna cliente DRF para requisições de API."""
    return APIClient()


@pytest.fixture
def payload_ativo() -> dict:
    """Payload válido para criação de servidor ativo."""
    return {
        "nome": "Gabriel Nascimento Arantes",
        "registro_funcional": "1234567",
        "cpf": "123.456.789-10",
        "status": STATUS_ATIVO,
        "cl": "01",
        "vinculo": "01",
        "cargo_atual": "Professor de Educação Infantil",
        "codigo_cargo": "1001",
        "situacao_funcional": SITUACAO_FUNCIONAL_ATIVO,
        "atividade": ATIVIDADE_REGENCIA,
        "tipo_vaga_ocupada": TIPO_VAGA_OCUPADA_DEFINITIVA,
        "realocado": False,
        "lotacao_codigo_eol": "400514",
        "lotacao_tipo_ue": "CEI",
        "lotacao_dre": "DRE Butantã",
        "lotacao_dre_codigo": "BT",
        "lotacao_nome_ue": "CEI Parque Previdência",
        "tipo_lotacao": TIPO_LOTACAO_DEFINITIVA,
        "exercicio_codigo_eol": "400274",
        "exercicio_tipo_ue": "EMEI",
        "exercicio_dre": "DRE Campo Limpo",
        "exercicio_dre_codigo": "CL",
        "exercicio_nome_ue": "EMEI Jardim Mitsutani",
        "readaptacao_tipo_laudo": TIPO_LAUDO_TEMPORARIO,
        "readaptacao_atividade": READAPTACAO_ATIVIDADE_DOCENTE,
        "classificacao_geral": 142,
        "data_convocacao": "2023-02-12",
        "data_escolha": "2023-02-22",
        "data_nomeacao": "2023-03-08",
        "liminar": False,
        "remocao": False,
    }


@pytest.fixture
def payload_vacanciado(payload_ativo: dict) -> dict:
    """Payload válido para criação de servidor vacanciado."""
    return {
        **payload_ativo,
        "nome": "Mariana Souza Lima",
        "registro_funcional": "7654321",
        "cpf": "987.654.321-00",
        "status": STATUS_VACANCIADO,
        "situacao_funcional": SITUACAO_FUNCIONAL_ENCERRADO,
        "atividade": ATIVIDADE_PAP,
        "data_encerramento_vinculo": "2025-06-15",
    }


@pytest.fixture
def servidor_ativo(db) -> Servidor:
    """Cria um servidor ativo no banco."""
    return Servidor.objects.create(
        nome="Gabriel Nascimento Arantes",
        registro_funcional="1234567",
        cpf="123.456.789-10",
        status=STATUS_ATIVO,
        cargo_atual="Professor de Educação Infantil",
        codigo_cargo="1001",
        situacao_funcional=SITUACAO_FUNCIONAL_ATIVO,
        atividade=ATIVIDADE_REGENCIA,
        tipo_vaga_ocupada=TIPO_VAGA_OCUPADA_DEFINITIVA,
        readaptacao_tipo_laudo=TIPO_LAUDO_TEMPORARIO,
        readaptacao_atividade=READAPTACAO_ATIVIDADE_DOCENTE,
        lotacao_codigo_eol="400514",
        lotacao_dre="DRE Butantã",
        tipo_lotacao=TIPO_LOTACAO_DEFINITIVA,
        realocado=False,
        liminar=False,
        remocao=False,
    )


@pytest.fixture
def servidor_vacanciado(db) -> Servidor:
    """Cria um servidor vacanciado no banco."""
    return Servidor.objects.create(
        nome="Mariana Souza Lima",
        registro_funcional="7654321",
        cpf="987.654.321-00",
        status=STATUS_VACANCIADO,
        cargo_atual="Professor de Educação Infantil",
        codigo_cargo="1001",
        situacao_funcional=SITUACAO_FUNCIONAL_ENCERRADO,
        atividade=ATIVIDADE_PAP,
        lotacao_codigo_eol="400274",
        lotacao_dre="DRE Campo Limpo",
        data_encerramento_vinculo=date(2025, 6, 15),
        liminar=True,
        remocao=False,
    )
