"""Testes unitários dos modelos do app servidores."""

from datetime import date

import pytest
from django.core.exceptions import ValidationError
from servidores.constants import STATUS_ATIVO, STATUS_VACANCIADO
from servidores.models import HistoricoAtualizacao, Servidor


def test_servidor_nao_eh_abstrato() -> None:
    """Servidor deve ser um modelo concreto."""
    assert Servidor._meta.abstract is False


@pytest.mark.django_db
def test_servidor_ativo_str_e_defaults(servidor_ativo: Servidor) -> None:
    """Verifica __str__, geração de uuid e defaults booleanos."""
    assert str(servidor_ativo) == "Gabriel Nascimento Arantes (1234567)"
    assert servidor_ativo.uuid is not None
    assert servidor_ativo.status == STATUS_ATIVO
    assert servidor_ativo.data_encerramento_vinculo is None
    assert servidor_ativo.realocado is False
    assert servidor_ativo.liminar is False
    assert servidor_ativo.remocao is False


@pytest.mark.django_db
def test_servidor_vacanciado_str(servidor_vacanciado: Servidor) -> None:
    """Verifica __str__ e uuid do servidor vacanciado."""
    assert str(servidor_vacanciado) == "Mariana Souza Lima (7654321)"
    assert servidor_vacanciado.uuid is not None
    assert servidor_vacanciado.status == STATUS_VACANCIADO


@pytest.mark.django_db
def test_servidor_vacanciado_exige_data_encerramento() -> None:
    """Servidor vacanciado não pode ser salvo sem data_encerramento_vinculo."""
    with pytest.raises(ValidationError):
        Servidor.objects.create(
            nome="Sem Data",
            registro_funcional="9999999",
            cpf="111.222.333-44",
            status=STATUS_VACANCIADO,
        )


@pytest.mark.django_db
def test_servidor_ativo_clean_rejeita_data_encerramento() -> None:
    """clean() rejeita ATIVO com data_encerramento_vinculo preenchida."""
    servidor = Servidor(
        nome="Ativo com data",
        registro_funcional="1111111",
        cpf="111.111.111-11",
        status=STATUS_ATIVO,
        data_encerramento_vinculo=date(2026, 1, 10),
    )
    with pytest.raises(ValidationError) as exc:
        servidor.clean()
    assert "data_encerramento_vinculo" in exc.value.message_dict


@pytest.mark.django_db
def test_managers_ativos_e_vacanciados(
    servidor_ativo: Servidor, servidor_vacanciado: Servidor
) -> None:
    """Managers devem filtrar corretamente por status."""
    assert Servidor.objects.ativos().filter(pk=servidor_ativo.pk).exists()
    assert not (
        Servidor.objects.ativos().filter(pk=servidor_vacanciado.pk).exists()
    )
    assert (
        Servidor.objects.vacanciados()
        .filter(pk=servidor_vacanciado.pk)
        .exists()
    )
    assert not (
        Servidor.objects.vacanciados().filter(pk=servidor_ativo.pk).exists()
    )


@pytest.mark.django_db
def test_transicao_ativo_para_vacanciado_e_retorno(
    servidor_ativo: Servidor,
) -> None:
    """O mesmo registro pode alternar entre ativo e vacanciado."""
    servidor_ativo.status = STATUS_VACANCIADO
    servidor_ativo.data_encerramento_vinculo = date(2026, 1, 10)
    servidor_ativo.save()
    servidor_ativo.refresh_from_db()
    assert servidor_ativo.status == STATUS_VACANCIADO
    assert servidor_ativo.data_encerramento_vinculo == date(2026, 1, 10)

    servidor_ativo.status = STATUS_ATIVO
    servidor_ativo.save()
    servidor_ativo.refresh_from_db()
    assert servidor_ativo.status == STATUS_ATIVO
    assert servidor_ativo.data_encerramento_vinculo is None


@pytest.mark.django_db
def test_historico_atualizacao_str(servidor_ativo: Servidor) -> None:
    """Verifica __str__ do histórico de atualização."""
    historico = HistoricoAtualizacao.objects.create(
        servidor=servidor_ativo,
        motivo="Correção cadastral",
        data_documento=date(2026, 3, 1),
        documento="Memorando 10/2026",
    )
    assert str(historico) == (
        f"Correção cadastral — {servidor_ativo.registro_funcional} "
        f"(2026-03-01)"
    )
