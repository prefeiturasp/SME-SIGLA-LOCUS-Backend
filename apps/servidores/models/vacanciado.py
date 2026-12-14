"""Modelo de servidor vacanciado."""

from auditlog.registry import auditlog
from django.db import models
from servidores.models.base import ServidorBase


class ServidorVacanciado(ServidorBase):
    """Servidor em vacância (vínculo encerrado no cargo base)."""

    # ------------------------------------------------------------------
    # Encerramento do vínculo
    # ------------------------------------------------------------------
    data_encerramento_vinculo = models.DateField(
        verbose_name="Data da escolha (encerramento do vínculo)",
        help_text=(
            "Informe esta data somente quando o cargo base deixar de "
            "estar ativo no sistema. Ao informar a data, esta pessoa "
            "aparecerá somente em Vacância."
        ),
    )

    class Meta:
        verbose_name = "Servidor vacanciado"
        verbose_name_plural = "Servidores vacanciados"
        ordering = ["nome", "-criado_em"]
        db_table = "servidores_vacanciados"


auditlog.register(ServidorVacanciado)
