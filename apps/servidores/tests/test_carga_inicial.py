"""Testes da massa de dados inicial de servidores."""

from servidores.constants import (
    READAPTACAO_ATIVIDADE_APOIO_EQUIPE_GESTORA,
    READAPTACAO_ATIVIDADE_APOIO_SECRETARIA_ESCOLAR,
    READAPTACAO_ATIVIDADE_DOCENTE,
    STATUS_ATIVO,
    STATUS_VACANCIADO,
    TIPO_LAUDO_DEFINITIVO,
    TIPO_LAUDO_TEMPORARIO,
    TIPO_LAUDO_TRABALHO,
    TIPO_VAGA_OCUPADA_DEFINITIVA,
    TIPO_VAGA_OCUPADA_OCUPADA,
    TIPO_VAGA_OCUPADA_PRECARIA,
)
from servidores.data.carga_inicial import (
    AMBIENTES_PERMITIDOS_CARGA,
    SERVIDORES_ATIVOS_INICIAIS,
    SERVIDORES_INICIAIS,
    SERVIDORES_VACANCIADOS_INICIAIS,
)


def test_carga_inicial_tem_duzentos_servidores() -> None:
    """Carga inicial monta 100 ativos e 100 vacanciados."""
    rfs = [item["registro_funcional"] for item in SERVIDORES_INICIAIS]
    cpfs = [item["cpf"] for item in SERVIDORES_INICIAIS]

    assert len(SERVIDORES_ATIVOS_INICIAIS) == 100
    assert len(SERVIDORES_VACANCIADOS_INICIAIS) == 100
    assert len(SERVIDORES_INICIAIS) == 200
    assert len(set(rfs)) == 200
    assert len(set(cpfs)) == 200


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


def test_carga_inicial_preenche_laudo_grupo_e_tipo_vaga() -> None:
    """Carga inicial preenche laudo, grupo e tipo de vaga."""
    laudos = {item["readaptacao_tipo_laudo"] for item in SERVIDORES_INICIAIS}
    grupos = {item["readaptacao_atividade"] for item in SERVIDORES_INICIAIS}
    vagas = {item["tipo_vaga_ocupada"] for item in SERVIDORES_INICIAIS}

    assert all(item["readaptacao_tipo_laudo"] for item in SERVIDORES_INICIAIS)
    assert all(item["readaptacao_atividade"] for item in SERVIDORES_INICIAIS)
    assert all(item["tipo_vaga_ocupada"] for item in SERVIDORES_INICIAIS)
    assert laudos == {
        TIPO_LAUDO_TEMPORARIO,
        TIPO_LAUDO_TRABALHO,
        TIPO_LAUDO_DEFINITIVO,
    }
    assert grupos == {
        READAPTACAO_ATIVIDADE_DOCENTE,
        READAPTACAO_ATIVIDADE_APOIO_EQUIPE_GESTORA,
        READAPTACAO_ATIVIDADE_APOIO_SECRETARIA_ESCOLAR,
    }
    assert vagas == {
        TIPO_VAGA_OCUPADA_DEFINITIVA,
        TIPO_VAGA_OCUPADA_PRECARIA,
        TIPO_VAGA_OCUPADA_OCUPADA,
    }


def test_ambientes_permitidos_carga() -> None:
    """Ambientes não produtivos liberam a carga inicial."""
    assert "local" in AMBIENTES_PERMITIDOS_CARGA
    assert "qa" in AMBIENTES_PERMITIDOS_CARGA
    assert "test" in AMBIENTES_PERMITIDOS_CARGA
    assert "homolog" in AMBIENTES_PERMITIDOS_CARGA
    assert "production" not in AMBIENTES_PERMITIDOS_CARGA
