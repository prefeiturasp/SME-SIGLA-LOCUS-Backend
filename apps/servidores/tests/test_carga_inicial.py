"""Testes da massa de dados inicial de servidores."""

from servidores.constants import STATUS_ATIVO, STATUS_VACANCIADO
from servidores.data.carga_inicial import (
    AMBIENTES_PERMITIDOS_CARGA,
    SERVIDORES_ATIVOS_INICIAIS,
    SERVIDORES_INICIAIS,
    SERVIDORES_VACANCIADOS_INICIAIS,
)


def test_carga_inicial_tem_quarenta_servidores() -> None:
    """Carga inicial monta 20 ativos e 20 vacanciados."""
    assert len(SERVIDORES_ATIVOS_INICIAIS) == 20
    assert len(SERVIDORES_VACANCIADOS_INICIAIS) == 20
    assert len(SERVIDORES_INICIAIS) == 40


def test_carga_inicial_ativos_e_vacanciados_com_status_correto() -> None:
    """Cada registro da carga traz status coerente com o conjunto."""
    assert all(
        item["status"] == STATUS_ATIVO for item in SERVIDORES_ATIVOS_INICIAIS
    )
    assert all(
        item["status"] == STATUS_VACANCIADO
        for item in SERVIDORES_VACANCIADOS_INICIAIS
    )
    assert all(
        item["data_encerramento_vinculo"] is None
        for item in SERVIDORES_ATIVOS_INICIAIS
    )
    assert all(
        item["data_encerramento_vinculo"] is not None
        for item in SERVIDORES_VACANCIADOS_INICIAIS
    )


def test_ambientes_permitidos_carga() -> None:
    """Ambientes não produtivos liberam a carga inicial."""
    assert "local" in AMBIENTES_PERMITIDOS_CARGA
    assert "qa" in AMBIENTES_PERMITIDOS_CARGA
    assert "test" in AMBIENTES_PERMITIDOS_CARGA
    assert "homolog" in AMBIENTES_PERMITIDOS_CARGA
    assert "production" not in AMBIENTES_PERMITIDOS_CARGA
