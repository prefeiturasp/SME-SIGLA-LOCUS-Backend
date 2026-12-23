"""Serializers do app servidores."""

from django.db import transaction
from rest_framework import serializers
from servidores.constants import STATUS_ATIVO, STATUS_VACANCIADO
from servidores.models import HistoricoAtualizacao, HistoricoStatus, Servidor


class ServidorSerializer(serializers.ModelSerializer):
    """Serializer unificado de servidores."""

    class Meta:
        model = Servidor
        fields = [
            "uuid",
            "status",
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
            "lotacao_dre_codigo",
            "lotacao_nome_ue",
            "tipo_lotacao",
            "exercicio_codigo_eol",
            "exercicio_tipo_ue",
            "exercicio_dre",
            "exercicio_dre_codigo",
            "exercicio_nome_ue",
            "readaptacao_tipo_laudo",
            "readaptacao_atividade",
            "data_encerramento_vinculo",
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

    def validate(self, attrs: dict) -> dict:
        """Valida data_encerramento_vinculo conforme o status da instância."""
        campo_enviado = "data_encerramento_vinculo" in attrs
        data_encerramento = attrs.get("data_encerramento_vinculo")
        status_instancia = getattr(self.instance, "status", None)

        if campo_enviado and data_encerramento is not None:
            if status_instancia == STATUS_VACANCIADO:
                raise serializers.ValidationError(
                    {
                        "data_encerramento_vinculo": (
                            "Este campo só deve ser informado quando o "
                            "servidor estiver ativo."
                        )
                    }
                )
            if status_instancia == STATUS_ATIVO:
                attrs["data_encerramento_vinculo"] = data_encerramento
                attrs["status"] = STATUS_VACANCIADO
                return attrs

        status = attrs.get("status", status_instancia or STATUS_ATIVO)
        data_final = attrs.get(
            "data_encerramento_vinculo",
            getattr(self.instance, "data_encerramento_vinculo", None),
        )
        if status == STATUS_VACANCIADO and not data_final:
            raise serializers.ValidationError(
                {
                    "data_encerramento_vinculo": (
                        "Obrigatória quando o status for Vacanciado."
                    )
                }
            )
        if status == STATUS_ATIVO and self.instance is None:
            attrs["data_encerramento_vinculo"] = None
        return attrs

    def update(self, instance: Servidor, validated_data: dict) -> Servidor:
        """Atualiza o servidor e registra vacância no histórico de status."""
        data_encerramento = None
        if instance.status == STATUS_ATIVO and validated_data.get(
            "data_encerramento_vinculo"
        ):
            data_encerramento = validated_data["data_encerramento_vinculo"]

        with transaction.atomic():
            instancia = super().update(instance, validated_data)
            if data_encerramento is not None:
                HistoricoStatus.objects.create(
                    servidor=instancia,
                    status=STATUS_VACANCIADO,
                    data=HistoricoStatus.datetime_de_data(data_encerramento),
                )
        return instancia


class HistoricoAtualizacaoSerializer(serializers.ModelSerializer):
    """Serializer de leitura e criação de histórico de atualizações."""

    servidor_uuid = serializers.UUIDField(
        source="servidor.uuid", read_only=True
    )
    servidor_registro_funcional = serializers.CharField(
        source="servidor.registro_funcional",
        read_only=True,
    )
    servidor_status = serializers.CharField(
        source="servidor.status",
        read_only=True,
    )

    class Meta:
        model = HistoricoAtualizacao
        fields = [
            "uuid",
            "servidor_uuid",
            "servidor_registro_funcional",
            "servidor_status",
            "motivo",
            "data_documento",
            "documento",
            "criado_em",
            "atualizado_em",
        ]
        read_only_fields = [
            "uuid",
            "servidor_uuid",
            "servidor_registro_funcional",
            "servidor_status",
            "criado_em",
            "atualizado_em",
        ]

    def create(self, validated_data: dict) -> HistoricoAtualizacao:
        """Cria o histórico vinculado ao servidor do contexto da view."""
        servidor = self.context["servidor"]
        return HistoricoAtualizacao.objects.create(
            servidor=servidor,
            **validated_data,
        )
