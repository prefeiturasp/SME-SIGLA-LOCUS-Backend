"""Serializers do app servidores."""

from rest_framework import serializers
from servidores.models import ServidorAtivo, ServidorVacanciado


class ServidorAtivoSerializer(serializers.ModelSerializer):
    """Serializer de servidores ativos."""

    class Meta:
        model = ServidorAtivo
        fields = [
            "uuid",
            "nome",
            "registro_funcional",
            "cpf",
            "cl",
            "vinculo",
            "cargo_atual",
            "codigo_cargo",
            "situacao_funcional",
            "atividade",
            "data_retorno_afastamento",
            "tipo_vaga_ocupada",
            "realocado",
            "lotacao_codigo_eol",
            "lotacao_tipo_ue",
            "lotacao_dre",
            "lotacao_nome_ue",
            "tipo_lotacao",
            "exercicio_codigo_eol",
            "exercicio_tipo_ue",
            "exercicio_dre",
            "exercicio_nome_ue",
            "readaptacao_tipo_laudo",
            "readaptacao_atividade",
            "classificacao_geral",
            "classificacao_nna",
            "classificacao_pcd",
            "data_convocacao",
            "data_escolha",
            "data_nomeacao",
            "liminar",
            "remocao",
            "criado_em",
            "atualizado_em",
        ]
        read_only_fields = ["uuid", "criado_em", "atualizado_em"]


class ServidorVacanciadoSerializer(serializers.ModelSerializer):
    """Serializer de servidores vacanciados."""

    class Meta:
        model = ServidorVacanciado
        fields = [
            "uuid",
            # Identificação
            "nome",
            "registro_funcional",
            "cpf",
            # Dados funcionais
            "cl",
            "vinculo",
            "cargo_atual",
            "codigo_cargo",
            "situacao_funcional",
            # Atividade
            "atividade",
            "data_retorno_afastamento",
            "tipo_vaga_ocupada",
            "realocado",
            # Lotação
            "lotacao_codigo_eol",
            "lotacao_tipo_ue",
            "lotacao_dre",
            "lotacao_nome_ue",
            "tipo_lotacao",
            # Exercício
            "exercicio_codigo_eol",
            "exercicio_tipo_ue",
            "exercicio_dre",
            "exercicio_nome_ue",
            # Readaptação funcional
            "readaptacao_tipo_laudo",
            "readaptacao_atividade",
            # Encerramento do vínculo
            "data_encerramento_vinculo",
            # Dados do concurso
            "classificacao_geral",
            "classificacao_nna",
            "classificacao_pcd",
            "data_convocacao",
            "data_escolha",
            "data_nomeacao",
            # Informações adicionais
            "liminar",
            "remocao",
            # Metadados
            "criado_em",
            "atualizado_em",
        ]
        read_only_fields = ["uuid", "criado_em", "atualizado_em"]
