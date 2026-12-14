"""Modelo abstrato com campos comuns de servidores."""

from core.models import BaseModel
from django.db import models
from servidores.constants import (
    ATIVIDADE_CHOICES,
    READAPTACAO_ATIVIDADE_CHOICES,
    SITUACAO_FUNCIONAL_CHOICES,
    TIPO_LAUDO_CHOICES,
    TIPO_LOTACAO_CHOICES,
    TIPO_VAGA_OCUPADA_CHOICES,
)


class ServidorBase(BaseModel):
    """Campos compartilhados entre servidores ativos e vacanciados."""

    # ------------------------------------------------------------------
    # Identificação
    # ------------------------------------------------------------------
    nome = models.CharField(max_length=255, verbose_name="Nome")
    registro_funcional = models.CharField(
        max_length=20,
        verbose_name="Registro funcional (RF)",
        db_index=True,
    )
    cpf = models.CharField(
        max_length=14,
        verbose_name="CPF",
        db_index=True,
    )

    # ------------------------------------------------------------------
    # Dados funcionais
    # ------------------------------------------------------------------
    cl = models.CharField(
        max_length=10,
        verbose_name="CL",
        blank=True,
        default="",
    )
    vinculo = models.CharField(
        max_length=10,
        verbose_name="Vínculo",
        blank=True,
        default="",
    )
    cargo_atual = models.CharField(
        max_length=255,
        verbose_name="Cargo atual",
        blank=True,
        default="",
    )
    codigo_cargo = models.CharField(
        max_length=20,
        verbose_name="Código do cargo",
        blank=True,
        default="",
    )
    situacao_funcional = models.CharField(
        max_length=50,
        choices=SITUACAO_FUNCIONAL_CHOICES,
        verbose_name="Situação funcional do cargo base",
        blank=True,
        default="",
    )

    # ------------------------------------------------------------------
    # Atividade
    # ------------------------------------------------------------------
    atividade = models.CharField(
        max_length=100,
        choices=ATIVIDADE_CHOICES,
        verbose_name="Atividade",
        blank=True,
        default="",
    )
    data_retorno_afastamento = models.DateField(
        verbose_name="Data de retorno do afastamento",
        null=True,
        blank=True,
    )
    tipo_vaga_ocupada = models.CharField(
        max_length=100,
        choices=TIPO_VAGA_OCUPADA_CHOICES,
        verbose_name="Tipo de vaga ocupada",
        blank=True,
        default="",
    )
    realocado = models.BooleanField(
        verbose_name="Realocado",
        default=False,
    )

    # ------------------------------------------------------------------
    # Lotação e exercício — Unidade de lotação
    # ------------------------------------------------------------------
    lotacao_codigo_eol = models.CharField(
        max_length=20,
        verbose_name="Código EOL (lotação)",
        blank=True,
        default="",
    )
    lotacao_tipo_ue = models.CharField(
        max_length=50,
        verbose_name="Tipo da UE (lotação)",
        blank=True,
        default="",
    )
    lotacao_dre = models.CharField(
        max_length=255,
        verbose_name="Diretoria Regional de Educação (lotação)",
        blank=True,
        default="",
    )
    lotacao_dre_codigo = models.CharField(
        max_length=10,
        verbose_name="Código da Diretoria Regional de Educação (lotação)",
        blank=True,
        default="",
    )
    lotacao_nome_ue = models.CharField(
        max_length=255,
        verbose_name="Nome da Unidade Educacional (lotação)",
        blank=True,
        default="",
    )
    tipo_lotacao = models.CharField(
        max_length=100,
        choices=TIPO_LOTACAO_CHOICES,
        verbose_name="Tipo de lotação",
        blank=True,
        default="",
    )

    # ------------------------------------------------------------------
    # Lotação e exercício — Unidade de exercício
    # ------------------------------------------------------------------
    exercicio_codigo_eol = models.CharField(
        max_length=20,
        verbose_name="Código EOL (exercício)",
        blank=True,
        default="",
    )
    exercicio_tipo_ue = models.CharField(
        max_length=50,
        verbose_name="Tipo da UE (exercício)",
        blank=True,
        default="",
    )
    exercicio_dre = models.CharField(
        max_length=255,
        verbose_name="Diretoria Regional de Educação (exercício)",
        blank=True,
        default="",
    )
    exercicio_dre_codigo = models.CharField(
        max_length=10,
        verbose_name="Código da Diretoria Regional de Educação (exercício)",
        blank=True,
        default="",
    )
    exercicio_nome_ue = models.CharField(
        max_length=255,
        verbose_name="Nome da Unidade Educacional (exercício)",
        blank=True,
        default="",
    )

    # ------------------------------------------------------------------
    # Readaptação funcional
    # ------------------------------------------------------------------
    readaptacao_tipo_laudo = models.CharField(
        max_length=100,
        choices=TIPO_LAUDO_CHOICES,
        verbose_name="Tipo de laudo",
        blank=True,
        default="",
    )
    readaptacao_atividade = models.CharField(
        max_length=100,
        choices=READAPTACAO_ATIVIDADE_CHOICES,
        verbose_name="Atividade (readaptação)",
        blank=True,
        default="",
    )

    # ------------------------------------------------------------------
    # Dados do concurso — Classificação
    # ------------------------------------------------------------------
    classificacao_geral = models.PositiveIntegerField(
        verbose_name="Classificação geral",
        null=True,
        blank=True,
    )
    classificacao_nna = models.PositiveIntegerField(
        verbose_name="Classificação NNA",
        null=True,
        blank=True,
    )
    classificacao_pcd = models.PositiveIntegerField(
        verbose_name="Classificação PCD",
        null=True,
        blank=True,
    )

    # ------------------------------------------------------------------
    # Dados do concurso — Etapas de ingresso
    # ------------------------------------------------------------------
    data_convocacao = models.DateField(
        verbose_name="Data da convocação",
        null=True,
        blank=True,
    )
    data_escolha = models.DateField(
        verbose_name="Data da escolha",
        null=True,
        blank=True,
    )
    data_nomeacao = models.DateField(
        verbose_name="Data da nomeação",
        null=True,
        blank=True,
    )

    # ------------------------------------------------------------------
    # Informações adicionais
    # ------------------------------------------------------------------
    liminar = models.BooleanField(
        verbose_name="Liminar",
        default=False,
    )
    remocao = models.BooleanField(
        verbose_name="Remoção",
        default=False,
    )

    class Meta:
        abstract = True
        ordering = ["nome", "-criado_em"]

    def __str__(self) -> str:
        """Retorne a representação textual do servidor."""
        return f"{self.nome} ({self.registro_funcional})"
