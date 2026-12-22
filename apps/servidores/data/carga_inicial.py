"""Carga inicial de servidores ativos e vacanciados (100 + 100)."""

import random
import re
from datetime import date

from servidores.constants import (
    ATIVIDADE_AFASTADO,
    ATIVIDADE_CEU_REGENCIA,
    ATIVIDADE_CIEJA_REGENCIA,
    ATIVIDADE_CLASSE_BILINGUE,
    ATIVIDADE_LAUDO_MEDICO,
    ATIVIDADE_PAAI,
    ATIVIDADE_PAEE,
    ATIVIDADE_PAP,
    ATIVIDADE_POA,
    ATIVIDADE_POED,
    ATIVIDADE_POEI,
    ATIVIDADE_POSL,
    ATIVIDADE_REGENCIA,
    ATIVIDADE_REGENCIA_EM_EMEBS,
    READAPTACAO_ATIVIDADE_APOIO_EQUIPE_GESTORA,
    READAPTACAO_ATIVIDADE_APOIO_SECRETARIA_ESCOLAR,
    READAPTACAO_ATIVIDADE_DOCENTE,
    SITUACAO_FUNCIONAL_AFASTADO,
    SITUACAO_FUNCIONAL_ATIVO,
    SITUACAO_FUNCIONAL_EM_EXERCICIO,
    SITUACAO_FUNCIONAL_ENCERRADO,
    STATUS_ATIVO,
    STATUS_VACANCIADO,
    TIPO_LAUDO_DEFINITIVO,
    TIPO_LAUDO_TEMPORARIO,
    TIPO_LAUDO_TRABALHO,
    TIPO_LOTACAO_DEFINITIVA,
    TIPO_LOTACAO_PRECARIA,
    TIPO_VAGA_OCUPADA_DEFINITIVA,
    TIPO_VAGA_OCUPADA_OCUPADA,
    TIPO_VAGA_OCUPADA_PRECARIA,
)

AMBIENTES_PERMITIDOS_CARGA = {"local", "qa", "test", "homolog"}

QUANTIDADE_SERVIDORES_INICIAIS = 200
QUANTIDADE_ATIVOS_INICIAIS = 100
QUANTIDADE_VACANCIADOS_INICIAIS = 100
QUANTIDADE_SERVIDORES_ADICIONAIS = 200
QUANTIDADE_ATIVOS_ADICIONAIS = 100
QUANTIDADE_VACANCIADOS_ADICIONAIS = 100
SEMENTE_CARGA_INICIAL = 20261222

DRES_CARGA_ADICIONAL = (
    "DRE Butantã",
    "DRE Campo Limpo",
    "DRE Ipiranga",
    "DRE Itaquera",
    "DRE Penha",
)

UNIDADES_BASE = [
    ("400514", "CEI", "DRE Butantã", "BT", "CEI Parque Previdência"),
    ("400274", "EMEI", "DRE Campo Limpo", "CL", "EMEI Jardim Mitsutani"),
    ("400034", "EMEF", "DRE Capela do Socorro", "CS", "EMEF Teotônio Vilela"),
    (
        "019532",
        "EMEF",
        "DRE Freguesia/Brasilândia",
        "FB",
        "EMEF João Domingues Sampaio",
    ),
    ("400163", "CEI", "DRE Guaianases", "G", "CEI Vila Yolanda"),
    ("019520", "EMEI", "DRE Ipiranga", "IP", "EMEI Antônio Bento"),
    ("400689", "EMEF", "DRE Itaquera", "IQ", "EMEF José Bonifácio"),
    ("400305", "CEI", "DRE Jaçanã/Tremembé", "JT", "CEI Jardim Brasil"),
    ("400302", "EMEI", "DRE Penha", "PE", "EMEI Vila Esperança"),
    ("093971", "EMEF", "DRE Pirituba/Jaraguá", "PJ", "EMEF Rodrigues Alves"),
    ("091731", "EMEF", "DRE Santo Amaro", "SA", "EMEF Alípio Corrêa Neto"),
    ("307788", "CEU", "DRE São Mateus", "SM", "CEU EMEF São Mateus"),
    ("091464", "EMEF", "DRE São Miguel", "MP", "EMEF Jardim Helena"),
    ("326236", "EMEI", "DRE Butantã", "BT", "EMEI Rio Pequeno"),
    ("309173", "CEI", "DRE Campo Limpo", "CL", "CEI Capão Redondo"),
    ("093998", "EMEF", "DRE Ipiranga", "IP", "EMEF Heliópolis"),
    ("019480", "EMEI", "DRE Itaquera", "IQ", "EMEI Parque do Carmo"),
    ("308354", "EMEF", "DRE Penha", "PE", "EMEF Cangaíba"),
]

UNIDADES_CARGA_ADICIONAL = [
    unidade for unidade in UNIDADES_BASE if unidade[2] in DRES_CARGA_ADICIONAL
]

# (nome, cpf, rf, vinculo, class_geral, class_nna, class_pcd)
_CANDIDATOS_ATIVOS = [
    (
        "Candidato 366.830.380-07",
        "366.830.380-07",
        "134393",
        "60108",
        1,
        None,
        None,
    ),
    (
        "Candidato 464.333.110-08",
        "464.333.110-08",
        "091635",
        "88803",
        2,
        None,
        None,
    ),
    (
        "Candidato 072.627.810-65",
        "072.627.810-65",
        "197763",
        "50979",
        3,
        None,
        None,
    ),
    (
        "Candidato 191.654.650-16",
        "191.654.650-16",
        "593581",
        "4878",
        4,
        None,
        None,
    ),
    (
        "Candidato 481.746.980-35",
        "481.746.980-35",
        "438853",
        "66322",
        5,
        None,
        None,
    ),
    (
        "Candidato 812.443.230-98",
        "812.443.230-98",
        "494961",
        "72325",
        6,
        None,
        None,
    ),
    (
        "Candidato 200.982.190-49",
        "200.982.190-49",
        "412340",
        "27723",
        7,
        None,
        None,
    ),
    (
        "Candidato 784.266.400-52",
        "784.266.400-52",
        "143737",
        "24521",
        8,
        None,
        None,
    ),
    (
        "Candidato 746.171.690-59",
        "746.171.690-59",
        "959958",
        "9992",
        9,
        None,
        None,
    ),
    (
        "Candidato 269.747.240-12",
        "269.747.240-12",
        "601645",
        "38846",
        10,
        None,
        None,
    ),
    (
        "Candidato 668.505.009-88",
        "668.505.009-88",
        "134394",
        "60109",
        11,
        None,
        None,
    ),
    (
        "Candidato 938.110.188-41",
        "938.110.188-41",
        "134395",
        "60110",
        12,
        1,
        None,
    ),
    (
        "Candidato 738.440.162-36",
        "738.440.162-36",
        "134396",
        "60111",
        13,
        None,
        None,
    ),
    (
        "Candidato 048.883.286-17",
        "048.883.286-17",
        "134397",
        "60112",
        14,
        2,
        None,
    ),
    (
        "Candidato 874.321.973-00",
        "874.321.973-00",
        "134398",
        "60113",
        15,
        None,
        None,
    ),
    (
        "Candidato 660.272.591-24",
        "660.272.591-24",
        "134399",
        "60114",
        16,
        None,
        None,
    ),
    (
        "Candidato 767.414.436-49",
        "767.414.436-49",
        "134400",
        "60115",
        17,
        None,
        None,
    ),
    (
        "Candidato 142.109.572-67",
        "142.109.572-67",
        "134401",
        "60116",
        18,
        None,
        None,
    ),
    (
        "Candidato 211.274.939-06",
        "211.274.939-06",
        "134402",
        "60117",
        19,
        None,
        None,
    ),
    (
        "Candidato 398.065.277-71",
        "398.065.277-71",
        "134403",
        "60118",
        20,
        None,
        None,
    ),
]

_CANDIDATOS_VACANCIADOS = [
    (
        "Candidato 127.704.924-62",
        "127.704.924-62",
        "134404",
        "60119",
        21,
        None,
        None,
    ),
    (
        "Candidato 796.076.704-18",
        "796.076.704-18",
        "134405",
        "60120",
        22,
        None,
        None,
    ),
    (
        "Candidato 238.816.220-39",
        "238.816.220-39",
        "134406",
        "60121",
        23,
        None,
        None,
    ),
    (
        "Candidato 476.473.213-07",
        "476.473.213-07",
        "134407",
        "60122",
        24,
        None,
        None,
    ),
    (
        "Candidato 310.613.498-45",
        "310.613.498-45",
        "134408",
        "60123",
        25,
        None,
        None,
    ),
    (
        "Candidato 655.395.906-43",
        "655.395.906-43",
        "134409",
        "60124",
        26,
        None,
        None,
    ),
    (
        "Candidato 328.346.472-32",
        "328.346.472-32",
        "134410",
        "60125",
        27,
        None,
        None,
    ),
    (
        "Candidato 704.944.183-03",
        "704.944.183-03",
        "134411",
        "60126",
        28,
        None,
        None,
    ),
    (
        "Candidato 892.267.190-47",
        "892.267.190-47",
        "134412",
        "60127",
        29,
        None,
        None,
    ),
    (
        "Candidato 713.081.851-46",
        "713.081.851-46",
        "134413",
        "60128",
        30,
        None,
        None,
    ),
    (
        "Candidato 488.828.729-55",
        "488.828.729-55",
        "134414",
        "60129",
        31,
        None,
        None,
    ),
    (
        "Candidato 070.467.700-85",
        "070.467.700-85",
        "134415",
        "60130",
        32,
        None,
        None,
    ),
    (
        "Candidato 251.429.693-59",
        "251.429.693-59",
        "134416",
        "60131",
        33,
        None,
        None,
    ),
    (
        "Candidato 725.213.980-80",
        "725.213.980-80",
        "134417",
        "60132",
        34,
        None,
        None,
    ),
    (
        "Candidato 680.767.465-15",
        "680.767.465-15",
        "134418",
        "60133",
        35,
        None,
        None,
    ),
    (
        "Candidato 374.118.740-27",
        "374.118.740-27",
        "134419",
        "60134",
        36,
        None,
        None,
    ),
    (
        "Candidato 042.927.974-47",
        "042.927.974-47",
        "134420",
        "60135",
        37,
        3,
        None,
    ),
    (
        "Candidato 150.926.747-68",
        "150.926.747-68",
        "134421",
        "60136",
        38,
        4,
        None,
    ),
    (
        "Candidato 478.069.940-17",
        "478.069.940-17",
        "134422",
        "60137",
        39,
        5,
        None,
    ),
    (
        "Candidato 380.216.923-91",
        "380.216.923-91",
        "134423",
        "60138",
        40,
        None,
        1,
    ),
]

_ATIVIDADES_CICLO = [
    ATIVIDADE_REGENCIA,
    ATIVIDADE_PAP,
    ATIVIDADE_POED,
    ATIVIDADE_POEI,
    ATIVIDADE_POA,
    ATIVIDADE_PAEE,
    ATIVIDADE_PAAI,
    ATIVIDADE_POSL,
    ATIVIDADE_CIEJA_REGENCIA,
    ATIVIDADE_CEU_REGENCIA,
    ATIVIDADE_CLASSE_BILINGUE,
    ATIVIDADE_REGENCIA_EM_EMEBS,
    ATIVIDADE_LAUDO_MEDICO,
    ATIVIDADE_AFASTADO,
]

_SITUACOES_ATIVOS = [
    SITUACAO_FUNCIONAL_ATIVO,
    SITUACAO_FUNCIONAL_EM_EXERCICIO,
    SITUACAO_FUNCIONAL_ATIVO,
    SITUACAO_FUNCIONAL_AFASTADO,
]

_TIPOS_VAGA = [
    TIPO_VAGA_OCUPADA_DEFINITIVA,
    TIPO_VAGA_OCUPADA_PRECARIA,
    TIPO_VAGA_OCUPADA_OCUPADA,
]

_TIPOS_LOTACAO = [
    TIPO_LOTACAO_DEFINITIVA,
    TIPO_LOTACAO_PRECARIA,
]

_TIPOS_LAUDO = [
    TIPO_LAUDO_TEMPORARIO,
    TIPO_LAUDO_TRABALHO,
    TIPO_LAUDO_DEFINITIVO,
]

_READAPTACOES = [
    READAPTACAO_ATIVIDADE_DOCENTE,
    READAPTACAO_ATIVIDADE_APOIO_EQUIPE_GESTORA,
    READAPTACAO_ATIVIDADE_APOIO_SECRETARIA_ESCOLAR,
]


def _montar_registro_base(
    idx: int,
    candidato: tuple,
    *,
    vacanciado: bool = False,
    unidades: list[tuple] | None = None,
) -> dict:
    nome, cpf, rf, vinculo, class_geral, class_nna, class_pcd = candidato
    unidades_base = unidades or UNIDADES_BASE
    lot_eol, lot_tipo, lot_dre, lot_dre_cod, lot_nome = unidades_base[
        idx % len(unidades_base)
    ]
    ex_eol, ex_tipo, ex_dre, ex_dre_cod, ex_nome = unidades_base[
        (idx + 3) % len(unidades_base)
    ]

    atividade = _ATIVIDADES_CICLO[idx % len(_ATIVIDADES_CICLO)]
    situacao = (
        SITUACAO_FUNCIONAL_ENCERRADO
        if vacanciado
        else _SITUACOES_ATIVOS[idx % len(_SITUACOES_ATIVOS)]
    )
    afastado = situacao == SITUACAO_FUNCIONAL_AFASTADO

    registro = {
        "nome": nome,
        "registro_funcional": rf,
        "cpf": cpf,
        "status": STATUS_VACANCIADO if vacanciado else STATUS_ATIVO,
        "cl": f"{(idx % 3) + 1:02d}",
        "vinculo": vinculo,
        "cargo_atual": "PROFESSOR DE EDUCACAO INFANTIL",
        "codigo_cargo": "1001",
        "situacao_funcional": situacao,
        "atividade": atividade,
        "data_retorno_afastamento": (
            date(2025, (idx % 12) + 1, 15) if afastado else None
        ),
        "tipo_vaga_ocupada": _TIPOS_VAGA[idx % len(_TIPOS_VAGA)],
        "realocado": idx % 4 == 0,
        "lotacao_codigo_eol": lot_eol,
        "lotacao_tipo_ue": lot_tipo,
        "lotacao_dre": lot_dre,
        "lotacao_dre_codigo": lot_dre_cod,
        "lotacao_nome_ue": lot_nome,
        "tipo_lotacao": _TIPOS_LOTACAO[idx % len(_TIPOS_LOTACAO)],
        "exercicio_codigo_eol": ex_eol,
        "exercicio_tipo_ue": ex_tipo,
        "exercicio_dre": ex_dre,
        "exercicio_dre_codigo": ex_dre_cod,
        "exercicio_nome_ue": ex_nome,
        "readaptacao_tipo_laudo": _TIPOS_LAUDO[idx % len(_TIPOS_LAUDO)],
        "readaptacao_atividade": _READAPTACOES[idx % len(_READAPTACOES)],
        "classificacao_geral": class_geral,
        "classificacao_nna": class_nna,
        "classificacao_pcd": class_pcd,
        "data_convocacao": date(2023, 2, (idx % 20) + 1),
        "data_escolha": date(2023, 3, (idx % 20) + 1),
        "data_nomeacao": date(2023, 4, (idx % 20) + 1),
        "liminar": idx % 7 == 0,
        "remocao": idx % 6 == 0,
        "data_encerramento_vinculo": (
            date(2025, (idx % 12) + 1, (idx % 25) + 1) if vacanciado else None
        ),
    }

    return registro


def _somente_digitos(valor: str) -> str:
    return re.sub(r"\D", "", valor)


def _formatar_cpf(digitos: str) -> str:
    return f"{digitos[:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:]}"


def _gerar_rf(rng: random.Random, usados: set[str]) -> str:
    while True:
        rf = f"{rng.randint(0, 999999):06d}"
        if rf not in usados:
            usados.add(rf)
            return rf


def _gerar_cpf_parecido(
    rng: random.Random,
    bases: list[str],
    usados: set[str],
) -> str:
    while True:
        base = list(_somente_digitos(rng.choice(bases)))
        quantidade_alteracoes = rng.choice((1, 2))
        posicoes = rng.sample(range(len(base)), quantidade_alteracoes)
        for posicao in posicoes:
            atual = base[posicao]
            novo = str(rng.randint(0, 9))
            while novo == atual:
                novo = str(rng.randint(0, 9))
            base[posicao] = novo
        cpf = _formatar_cpf("".join(base))
        if cpf not in usados:
            usados.add(cpf)
            return cpf


def _gerar_vinculo(rng: random.Random) -> str:
    tamanho = rng.choice((4, 5))
    minimo = 10 ** (tamanho - 1)
    maximo = (10**tamanho) - 1
    return str(rng.randint(minimo, maximo))


def _completar_candidatos(
    candidatos_base: list[tuple],
    quantidade: int,
    rng: random.Random,
    rfs_usados: set[str],
    cpfs_usados: set[str],
    bases_cpf: list[str],
) -> list[tuple]:
    """Completa a lista de candidatos até a quantidade da carga inicial."""
    candidatos = list(candidatos_base)
    while len(candidatos) < quantidade:
        cpf = _gerar_cpf_parecido(rng, bases_cpf, cpfs_usados)
        indice = len(candidatos) + 1
        candidatos.append(
            (
                f"Candidato {cpf}",
                cpf,
                _gerar_rf(rng, rfs_usados),
                _gerar_vinculo(rng),
                indice,
                1 if indice % 11 == 0 else None,
                1 if indice % 13 == 0 else None,
            )
        )
    return candidatos


_CPFS_BASE_CARGA = [
    candidato[1]
    for candidato in (*_CANDIDATOS_ATIVOS, *_CANDIDATOS_VACANCIADOS)
]
_RNG_CARGA_INICIAL = random.Random(SEMENTE_CARGA_INICIAL)
_RFS_CARGA_INICIAL = {
    candidato[2]
    for candidato in (*_CANDIDATOS_ATIVOS, *_CANDIDATOS_VACANCIADOS)
}
_CPFS_CARGA_INICIAL = set(_CPFS_BASE_CARGA)

_CANDIDATOS_ATIVOS_CARGA = _completar_candidatos(
    _CANDIDATOS_ATIVOS,
    QUANTIDADE_ATIVOS_INICIAIS,
    _RNG_CARGA_INICIAL,
    _RFS_CARGA_INICIAL,
    _CPFS_CARGA_INICIAL,
    _CPFS_BASE_CARGA,
)
_CANDIDATOS_VACANCIADOS_CARGA = _completar_candidatos(
    _CANDIDATOS_VACANCIADOS,
    QUANTIDADE_VACANCIADOS_INICIAIS,
    _RNG_CARGA_INICIAL,
    _RFS_CARGA_INICIAL,
    _CPFS_CARGA_INICIAL,
    _CPFS_BASE_CARGA,
)

SERVIDORES_ATIVOS_INICIAIS = [
    _montar_registro_base(idx, candidato, vacanciado=False)
    for idx, candidato in enumerate(_CANDIDATOS_ATIVOS_CARGA)
]

SERVIDORES_VACANCIADOS_INICIAIS = [
    _montar_registro_base(idx, candidato, vacanciado=True)
    for idx, candidato in enumerate(_CANDIDATOS_VACANCIADOS_CARGA)
]

SERVIDORES_INICIAIS = (
    SERVIDORES_ATIVOS_INICIAIS + SERVIDORES_VACANCIADOS_INICIAIS
)

_CPFS_BASE = _CPFS_BASE_CARGA


def montar_servidores_adicionais(
    quantidade: int = QUANTIDADE_SERVIDORES_ADICIONAIS,
    *,
    rfs_existentes: set[str] | None = None,
    cpfs_existentes: set[str] | None = None,
    semente: int | None = None,
) -> list[dict]:
    """Monta servidores adicionais com o mesmo formato da carga inicial."""
    rng = random.Random(semente)
    rfs_usados = set(rfs_existentes or [])
    cpfs_usados = set(cpfs_existentes or [])
    quantidade_ativos = quantidade // 2
    registros: list[dict] = []

    for idx in range(quantidade):
        vacanciado = idx >= quantidade_ativos
        cpf = _gerar_cpf_parecido(rng, _CPFS_BASE, cpfs_usados)
        candidato = (
            f"Candidato {cpf}",
            cpf,
            _gerar_rf(rng, rfs_usados),
            _gerar_vinculo(rng),
            idx + 41,
            1 if idx % 11 == 0 else None,
            1 if idx % 13 == 0 else None,
        )
        registros.append(
            _montar_registro_base(
                idx,
                candidato,
                vacanciado=vacanciado,
                unidades=UNIDADES_CARGA_ADICIONAL,
            )
        )

    return registros
