"""Filtros de listagem de servidores."""

import django_filters
from servidores.constants import STATUS_CHOICES
from servidores.models import Servidor


class ServidorFilterSet(django_filters.FilterSet):
    """Filtros para servidores."""

    nome = django_filters.CharFilter(lookup_expr="icontains")
    registro_funcional = django_filters.CharFilter(lookup_expr="iexact")
    cpf = django_filters.CharFilter(lookup_expr="iexact")
    cargo_atual = django_filters.CharFilter(lookup_expr="icontains")
    codigo_cargo = django_filters.CharFilter(lookup_expr="iexact")
    status = django_filters.ChoiceFilter(choices=STATUS_CHOICES)
    situacao_funcional = django_filters.CharFilter(lookup_expr="iexact")
    atividade = django_filters.CharFilter(lookup_expr="iexact")
    lotacao_codigo_eol = django_filters.CharFilter(lookup_expr="iexact")
    lotacao_dre = django_filters.CharFilter(lookup_expr="icontains")
    tipo_vaga_ocupada = django_filters.CharFilter(lookup_expr="iexact")
    readaptacao_tipo_laudo = django_filters.CharFilter(lookup_expr="iexact")
    readaptacao_atividade = django_filters.CharFilter(lookup_expr="iexact")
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
    realocado = django_filters.BooleanFilter()
    liminar = django_filters.BooleanFilter()
    remocao = django_filters.BooleanFilter()

    class Meta:
        model = Servidor
        fields = [
            "nome",
            "registro_funcional",
            "cpf",
            "cargo_atual",
            "codigo_cargo",
            "status",
            "situacao_funcional",
            "atividade",
            "lotacao_codigo_eol",
            "lotacao_dre",
            "tipo_vaga_ocupada",
            "readaptacao_tipo_laudo",
            "readaptacao_atividade",
            "exercicio_codigo_eol",
            "data_encerramento_vinculo",
            "realocado",
            "liminar",
            "remocao",
        ]
