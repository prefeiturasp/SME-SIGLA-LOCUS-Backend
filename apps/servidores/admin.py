"""Admin do app servidores."""

from django.contrib import admin
from servidores.models import HistoricoAtualizacao, HistoricoStatus, Servidor


@admin.register(Servidor)
class ServidorAdmin(admin.ModelAdmin):
    """Admin de servidores."""

    list_display = (
        "nome",
        "registro_funcional",
        "cpf",
        "status",
        "cargo_atual",
        "situacao_funcional",
        "data_encerramento_vinculo",
        "criado_em",
    )
    search_fields = ("nome", "registro_funcional", "cpf")
    list_filter = (
        "status",
        "situacao_funcional",
        "atividade",
        "realocado",
    )
    readonly_fields = ("uuid", "criado_em", "atualizado_em")


@admin.register(HistoricoAtualizacao)
class HistoricoAtualizacaoAdmin(admin.ModelAdmin):
    """Admin de históricos de atualização."""

    list_display = (
        "motivo",
        "servidor",
        "data_documento",
        "criado_em",
    )
    search_fields = (
        "motivo",
        "documento",
        "servidor__registro_funcional",
        "servidor__nome",
    )
    list_filter = ("data_documento",)
    readonly_fields = ("uuid", "criado_em", "atualizado_em")
    raw_id_fields = ("servidor",)


@admin.register(HistoricoStatus)
class HistoricoStatusAdmin(admin.ModelAdmin):
    """Admin de históricos de alteração de status."""

    list_display = (
        "servidor",
        "status",
        "data",
        "criado_em",
    )
    search_fields = (
        "servidor__registro_funcional",
        "servidor__nome",
    )
    list_filter = ("status", "data")
    readonly_fields = ("uuid", "criado_em", "atualizado_em")
    raw_id_fields = ("servidor",)
