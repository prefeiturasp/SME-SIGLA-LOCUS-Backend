"""Modelo de histórico de alteração de status do servidor."""

from datetime import date, datetime, time

from auditlog.registry import auditlog
from core.models import BaseModel
from django.db import models
from django.utils import timezone
from servidores.constants import STATUS_CHOICES


class HistoricoStatus(BaseModel):
    """Registro de mudança de status (ATIVO ou VACANCIADO) do servidor."""

    servidor = models.ForeignKey(
        "servidores.Servidor",
        on_delete=models.CASCADE,
        related_name="historicos_status",
        verbose_name="Servidor",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        verbose_name="Status",
        db_index=True,
    )
    data = models.DateTimeField(
        verbose_name="Data",
    )

    class Meta:
        verbose_name = "Histórico de status"
        verbose_name_plural = "Históricos de status"
        ordering = ["-data", "-criado_em"]
        db_table = "servidores_historico_status"

    def __str__(self) -> str:
        """Retorne a representação textual do histórico de status."""
        return (
            f"{self.status} — {self.servidor.registro_funcional} "
            f"({self.data})"
        )

    @staticmethod
    def datetime_de_data(valor: date | datetime) -> datetime:
        """Converta date de encerramento em datetime timezone-aware."""
        dt = (
            valor
            if isinstance(valor, datetime)
            else datetime.combine(valor, time.min)
        )
        if timezone.is_naive(dt):
            return timezone.make_aware(dt)
        return dt


auditlog.register(HistoricoStatus)
