"""Testes unitários dos modelos do app servidores."""

import pytest
from django.db import IntegrityError
from servidores.models import ServidorAtivo, ServidorBase, ServidorVacanciado


def test_servidor_base_eh_abstrato() -> None:
    """ServidorBase deve ser abstrato e os modelos concretos não."""
    assert ServidorBase._meta.abstract is True
    assert ServidorAtivo._meta.abstract is False
    assert ServidorVacanciado._meta.abstract is False


@pytest.mark.django_db
def test_servidor_ativo_str_e_defaults(servidor_ativo: ServidorAtivo) -> None:
    """Verifica __str__, geração de uuid e defaults booleanos."""
    assert str(servidor_ativo) == "Gabriel Nascimento Arantes (1234567)"
    assert servidor_ativo.uuid is not None
    assert servidor_ativo.realocado is False
    assert servidor_ativo.liminar is False
    assert servidor_ativo.remocao is False


@pytest.mark.django_db
def test_servidor_vacanciado_str(
    servidor_vacanciado: ServidorVacanciado,
) -> None:
    """Verifica __str__ e uuid do servidor vacanciado."""
    assert str(servidor_vacanciado) == "Mariana Souza Lima (7654321)"
    assert servidor_vacanciado.uuid is not None


@pytest.mark.django_db
def test_servidor_vacanciado_exige_data_encerramento() -> None:
    """ServidorVacanciado não pode ser salvo sem data_encerramento_vinculo."""
    with pytest.raises(IntegrityError):
        ServidorVacanciado.objects.create(
            nome="Sem Data",
            registro_funcional="9999999",
            cpf="111.222.333-44",
        )
