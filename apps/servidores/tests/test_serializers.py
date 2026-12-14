"""Testes unitários dos serializers do app servidores."""

import uuid

import pytest
from servidores.serializers import (
    ServidorAtivoSerializer,
    ServidorVacanciadoSerializer,
)


@pytest.mark.django_db
def test_serializer_ativo_valido(payload_ativo: dict) -> None:
    """Payload válido deve passar na validação e criar ServidorAtivo."""
    serializer = ServidorAtivoSerializer(data=payload_ativo)
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.nome == payload_ativo["nome"]
    assert instancia.situacao_funcional == payload_ativo["situacao_funcional"]


def test_serializer_ativo_rejeita_choices_invalidos(
    payload_ativo: dict,
) -> None:
    """Valores fora dos choices definidos devem ser rejeitados."""
    invalido = {
        **payload_ativo,
        "situacao_funcional": "INVALIDO",
        "atividade": "INVALIDA",
        "tipo_vaga_ocupada": "INVALIDA",
        "tipo_lotacao": "INVALIDA",
        "readaptacao_tipo_laudo": "INVALIDO",
        "readaptacao_atividade": "INVALIDA",
    }
    serializer = ServidorAtivoSerializer(data=invalido)
    assert not serializer.is_valid()
    for campo in (
        "situacao_funcional",
        "atividade",
        "tipo_vaga_ocupada",
        "tipo_lotacao",
        "readaptacao_tipo_laudo",
        "readaptacao_atividade",
    ):
        assert campo in serializer.errors


@pytest.mark.django_db
def test_serializer_ativo_ignora_uuid_no_payload(payload_ativo: dict) -> None:
    """Campo uuid é read-only e não pode ser sobrescrito na criação."""
    uuid_enviado = uuid.uuid4()
    serializer = ServidorAtivoSerializer(
        data={**payload_ativo, "uuid": str(uuid_enviado)}
    )
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.uuid != uuid_enviado


def test_serializer_vacanciado_exige_data_encerramento(
    payload_vacanciado: dict,
) -> None:
    """ServidorVacanciadoSerializer exige data_encerramento_vinculo."""
    sem_data = {
        k: v
        for k, v in payload_vacanciado.items()
        if k != "data_encerramento_vinculo"
    }
    serializer = ServidorVacanciadoSerializer(data=sem_data)
    assert not serializer.is_valid()
    assert "data_encerramento_vinculo" in serializer.errors


@pytest.mark.django_db
def test_serializer_vacanciado_valido(payload_vacanciado: dict) -> None:
    """Payload válido deve criar ServidorVacanciado."""
    serializer = ServidorVacanciadoSerializer(data=payload_vacanciado)
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert str(instancia.data_encerramento_vinculo) == "2025-06-15"
