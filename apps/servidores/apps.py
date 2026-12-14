"""AppConfig do app servidores."""

from django.apps import AppConfig


class ServidoresConfig(AppConfig):
    """Configuração do app servidores."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "servidores"
    verbose_name = "Servidores"
