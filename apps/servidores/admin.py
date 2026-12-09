"""Admin do app servidores."""

from django.contrib import admin
from servidores.models import ServidorAtivo, ServidorVacanciado


@admin.register(ServidorAtivo)
class ServidorAtivoAdmin(admin.ModelAdmin):
    """Admin de servidores ativos."""

    list_display = (
        "nome",
        "registro_funcional",
        "cpf",
        "cargo_atual",
        "situacao_funcional",
        "criado_em",
    )
    search_fields = ("nome", "registro_funcional", "cpf")
    list_filter = ("situacao_funcional", "atividade", "realocado")
    readonly_fields = ("uuid", "criado_em", "atualizado_em")


@admin.register(ServidorVacanciado)
class ServidorVacanciadoAdmin(admin.ModelAdmin):
    """Admin de servidores vacanciados."""

    list_display = (
        "nome",
        "registro_funcional",
        "cpf",
        "cargo_atual",
        "data_encerramento_vinculo",
        "criado_em",
    )
    search_fields = ("nome", "registro_funcional", "cpf")
    list_filter = ("situacao_funcional", "atividade")
    readonly_fields = ("uuid", "criado_em", "atualizado_em")
