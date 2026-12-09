"""Carga inicial de servidores ativos e vacanciados em ambientes não produtivos."""

from django.conf import settings
from django.db import migrations

from servidores.data.carga_inicial import (
    AMBIENTES_PERMITIDOS_CARGA,
    SERVIDORES_ATIVOS_INICIAIS,
    SERVIDORES_VACANCIADOS_INICIAIS,
)


def _ambiente_permite_carga() -> bool:
    ambiente = getattr(settings, "DJANGO_ENVIRONMENT", "").strip().lower()
    return ambiente in AMBIENTES_PERMITIDOS_CARGA


def popular_servidores(apps, schema_editor) -> None:
    """Insere 20 servidores ativos e 20 vacanciados fora de produção."""
    if not _ambiente_permite_carga():
        return

    ServidorAtivo = apps.get_model("servidores", "ServidorAtivo")
    ServidorVacanciado = apps.get_model("servidores", "ServidorVacanciado")

    for dados in SERVIDORES_ATIVOS_INICIAIS:
        ServidorAtivo.objects.get_or_create(
            cpf=dados["cpf"],
            defaults=dados,
        )

    for dados in SERVIDORES_VACANCIADOS_INICIAIS:
        ServidorVacanciado.objects.get_or_create(
            cpf=dados["cpf"],
            defaults=dados,
        )


def remover_servidores(apps, schema_editor) -> None:
    """Remove os registros inseridos pela carga inicial."""
    if not _ambiente_permite_carga():
        return

    ServidorAtivo = apps.get_model("servidores", "ServidorAtivo")
    ServidorVacanciado = apps.get_model("servidores", "ServidorVacanciado")

    cpfs_ativos = [d["cpf"] for d in SERVIDORES_ATIVOS_INICIAIS]
    cpfs_vacanciados = [d["cpf"] for d in SERVIDORES_VACANCIADOS_INICIAIS]

    ServidorAtivo.objects.filter(cpf__in=cpfs_ativos).delete()
    ServidorVacanciado.objects.filter(cpf__in=cpfs_vacanciados).delete()


class Migration(migrations.Migration):
    """Data migration de carga inicial de servidores."""

    dependencies = [
        ("servidores", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(popular_servidores, remover_servidores),
    ]
