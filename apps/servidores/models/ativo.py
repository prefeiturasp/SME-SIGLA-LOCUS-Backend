"""Modelo de servidor ativo."""

from auditlog.registry import auditlog
from servidores.models.base import ServidorBase


class ServidorAtivo(ServidorBase):
    """Servidor com vínculo ativo no sistema."""

    class Meta:
        verbose_name = "Servidor ativo"
        verbose_name_plural = "Servidores ativos"
        ordering = ["nome", "-criado_em"]
        db_table = "servidores_ativos"


auditlog.register(ServidorAtivo)
