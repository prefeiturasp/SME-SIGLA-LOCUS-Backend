"""Testes unitários dos serializers do app servidores."""

import uuid

import pytest
from servidores.constants import STATUS_ATIVO, STATUS_VACANCIADO
from servidores.serializers import ServidorSerializer


@pytest.mark.django_db
def test_serializer_ativo_valido(payload_ativo: dict) -> None:
    """Payload válido deve passar na validação e criar Servidor ativo."""
    serializer = ServidorSerializer(data=payload_ativo)
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.nome == payload_ativo["nome"]
    assert instancia.status == STATUS_ATIVO
    assert instancia.situacao_funcional == payload_ativo["situacao_funcional"]
    assert instancia.data_encerramento_vinculo is None


@pytest.mark.django_db
def test_serializer_ativo_rejeita_choices_invalidos(
    payload_ativo: dict,
) -> None:
    """Valores fora dos choices definidos devem ser rejeitados."""
    invalido = {
        **payload_ativo,
        "status": "INVALIDO",
        "situacao_funcional": "INVALIDO",
        "atividade": "INVALIDA",
        "tipo_vaga_ocupada": "INVALIDA",
        "tipo_lotacao": "INVALIDA",
        "readaptacao_tipo_laudo": "INVALIDO",
        "readaptacao_atividade": "INVALIDA",
    }
    serializer = ServidorSerializer(data=invalido)
    assert not serializer.is_valid()
    for campo in (
        "status",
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
    serializer = ServidorSerializer(
        data={**payload_ativo, "uuid": str(uuid_enviado)}
    )
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.uuid != uuid_enviado


@pytest.mark.django_db
def test_serializer_vacanciado_exige_data_encerramento(
    payload_vacanciado: dict,
) -> None:
    """Servidor vacanciado exige data_encerramento_vinculo."""
    sem_data = {
        k: v
        for k, v in payload_vacanciado.items()
        if k != "data_encerramento_vinculo"
    }
    serializer = ServidorSerializer(data=sem_data)
    assert not serializer.is_valid()
    assert "data_encerramento_vinculo" in serializer.errors


@pytest.mark.django_db
def test_serializer_vacanciado_valido(payload_vacanciado: dict) -> None:
    """Payload válido deve criar Servidor vacanciado."""
    serializer = ServidorSerializer(data=payload_vacanciado)
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.status == STATUS_VACANCIADO
    assert str(instancia.data_encerramento_vinculo) == "2025-06-15"


@pytest.mark.django_db
def test_serializer_ativo_limpa_data_encerramento(payload_ativo: dict) -> None:
    """Na criação, ATIVO descarta data_encerramento_vinculo enviada."""
    serializer = ServidorSerializer(
        data={
            **payload_ativo,
            "data_encerramento_vinculo": "2025-06-15",
        }
    )
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.status == STATUS_ATIVO
    assert instancia.data_encerramento_vinculo is None


@pytest.mark.django_db
def test_serializer_update_ativo_com_data_encerramento(
    servidor_ativo,
) -> None:
    """ATIVO aceita data_encerramento_vinculo e passa a vacanciado."""
    serializer = ServidorSerializer(
        servidor_ativo,
        data={"data_encerramento_vinculo": "2026-03-10"},
        partial=True,
    )
    assert serializer.is_valid(), serializer.errors
    instancia = serializer.save()
    assert instancia.status == STATUS_VACANCIADO
    assert str(instancia.data_encerramento_vinculo) == "2026-03-10"
    historico = instancia.historicos_status.get()
    assert historico.status == STATUS_VACANCIADO
    assert historico.data.date().isoformat() == "2026-03-10"


@pytest.mark.django_db
def test_serializer_update_vacanciado_rejeita_data_encerramento(
    servidor_vacanciado,
) -> None:
    """Instância VACANCIADO rejeita data_encerramento_vinculo."""
    serializer = ServidorSerializer(
        servidor_vacanciado,
        data={"data_encerramento_vinculo": "2026-03-10"},
        partial=True,
    )
    assert not serializer.is_valid()
    assert "data_encerramento_vinculo" in serializer.errors
    erro = str(serializer.errors["data_encerramento_vinculo"]).lower()
    assert "ativo" in erro


@pytest.mark.django_db
def test_serializer_historico_cria_vinculado_ao_servidor(
    servidor_ativo,
) -> None:
    """HistoricoAtualizacaoSerializer cria registro ligado ao servidor."""
    from servidores.serializers import HistoricoAtualizacaoSerializer

    serializer = HistoricoAtualizacaoSerializer(
        data={
            "motivo": "Atualização de lotação",
            "data_documento": "2026-03-15",
            "documento": "Memorando SME 123/2026",
        },
        context={"servidor": servidor_ativo},
    )
    assert serializer.is_valid(), serializer.errors
    historico = serializer.save()
    assert historico.servidor_id == servidor_ativo.id
    assert historico.motivo == "Atualização de lotação"
