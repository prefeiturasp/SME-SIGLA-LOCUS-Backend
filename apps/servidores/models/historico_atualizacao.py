"""Modelo de histórico de atualizações de servidores."""

from auditlog.registry import auditlog
from core.models import BaseModel
from django.db import models


class HistoricoAtualizacao(BaseModel):
    """Registro de documento/motivo associado a uma atualização cadastral."""

    servidor = models.ForeignKey(
        "servidores.Servidor",
        on_delete=models.CASCADE,
        related_name="historicos_atualizacao",
        verbose_name="Servidor",
    )
    motivo = models.CharField(
        max_length=255,
        verbose_name="Motivo",
    )
    data_documento = models.DateField(
        verbose_name="Data do documento",
    )
    documento = models.TextField(
        verbose_name="Documento",
    )

    class Meta:
        verbose_name = "Histórico de atualização"
        verbose_name_plural = "Históricos de atualização"
        ordering = ["-data_documento", "-criado_em"]
        db_table = "servidores_historico_atualizacoes"

    def __str__(self) -> str:
        """Retorne a representação textual do histórico."""
        return (
            f"{self.motivo} — {self.servidor.registro_funcional} "
            f"({self.data_documento})"
        )


auditlog.register(HistoricoAtualizacao)
