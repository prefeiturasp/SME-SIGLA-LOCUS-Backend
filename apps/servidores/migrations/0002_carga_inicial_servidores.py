"""Carga inicial de servidores ativos e vacanciados em ambientes não produtivos."""

from django.conf import settings
from django.db import migrations

from servidores.data.carga_inicial import (
    AMBIENTES_PERMITIDOS_CARGA,
    SERVIDORES_INICIAIS,
)


def _ambiente_permite_carga() -> bool:
    ambiente = getattr(settings, "DJANGO_ENVIRONMENT", "").strip().lower()
    return ambiente in AMBIENTES_PERMITIDOS_CARGA


def popular_servidores(apps, schema_editor) -> None:
    """Insere 40 servidores (20 ativos + 20 vacanciados) fora de produção."""
    if not _ambiente_permite_carga():
        return

    Servidor = apps.get_model("servidores", "Servidor")

    for dados in SERVIDORES_INICIAIS:
        Servidor.objects.get_or_create(
            cpf=dados["cpf"],
            defaults=dados,
        )


def remover_servidores(apps, schema_editor) -> None:
    """Remove os registros inseridos pela carga inicial."""
    if not _ambiente_permite_carga():
        return

    Servidor = apps.get_model("servidores", "Servidor")
    cpfs = [d["cpf"] for d in SERVIDORES_INICIAIS]
    Servidor.objects.filter(cpf__in=cpfs).delete()


class Migration(migrations.Migration):
    """Data migration de carga inicial de servidores."""

    dependencies = [
        ("servidores", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(popular_servidores, remover_servidores),
    ]
