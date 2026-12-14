"""Filtros de listagem de servidores."""

import django_filters
from servidores.models import ServidorAtivo, ServidorVacanciado


class ServidorAtivoFilterSet(django_filters.FilterSet):
    """Filtros para servidores ativos."""

    nome = django_filters.CharFilter(lookup_expr="icontains")
    registro_funcional = django_filters.CharFilter(lookup_expr="iexact")
    cpf = django_filters.CharFilter(lookup_expr="iexact")
    cargo_atual = django_filters.CharFilter(lookup_expr="icontains")
    codigo_cargo = django_filters.CharFilter(lookup_expr="iexact")
    situacao_funcional = django_filters.CharFilter(lookup_expr="iexact")
    atividade = django_filters.CharFilter(lookup_expr="iexact")
    lotacao_codigo_eol = django_filters.CharFilter(lookup_expr="iexact")
    lotacao_dre = django_filters.CharFilter(lookup_expr="icontains")
    exercicio_codigo_eol = django_filters.CharFilter(lookup_expr="iexact")
    realocado = django_filters.BooleanFilter()
    liminar = django_filters.BooleanFilter()
    remocao = django_filters.BooleanFilter()

    class Meta:
        model = ServidorAtivo
        fields = [
            "nome",
            "registro_funcional",
            "cpf",
            "cargo_atual",
            "codigo_cargo",
            "situacao_funcional",
            "atividade",
            "lotacao_codigo_eol",
            "lotacao_dre",
            "exercicio_codigo_eol",
            "realocado",
            "liminar",
            "remocao",
        ]


class ServidorVacanciadoFilterSet(django_filters.FilterSet):
    """Filtros para servidores vacanciados."""

    nome = django_filters.CharFilter(lookup_expr="icontains")
    registro_funcional = django_filters.CharFilter(lookup_expr="iexact")
    cpf = django_filters.CharFilter(lookup_expr="iexact")
    cargo_atual = django_filters.CharFilter(lookup_expr="icontains")
    codigo_cargo = django_filters.CharFilter(lookup_expr="iexact")
    situacao_funcional = django_filters.CharFilter(lookup_expr="iexact")
    atividade = django_filters.CharFilter(lookup_expr="iexact")
    lotacao_codigo_eol = django_filters.CharFilter(lookup_expr="iexact")
    lotacao_dre = django_filters.CharFilter(lookup_expr="icontains")
    exercicio_codigo_eol = django_filters.CharFilter(lookup_expr="iexact")
    data_encerramento_vinculo = django_filters.DateFilter()
    data_encerramento_vinculo_inicio = django_filters.DateFilter(
        field_name="data_encerramento_vinculo",
        lookup_expr="gte",
    )
    data_encerramento_vinculo_fim = django_filters.DateFilter(
        field_name="data_encerramento_vinculo",
        lookup_expr="lte",
    )
    liminar = django_filters.BooleanFilter()
    remocao = django_filters.BooleanFilter()

    class Meta:
        model = ServidorVacanciado
        fields = [
            "nome",
            "registro_funcional",
            "cpf",
            "cargo_atual",
            "codigo_cargo",
            "situacao_funcional",
            "atividade",
            "lotacao_codigo_eol",
            "lotacao_dre",
            "exercicio_codigo_eol",
            "data_encerramento_vinculo",
            "liminar",
            "remocao",
        ]
