"""Modelos do app servidores."""

from servidores.models.historico_atualizacao import HistoricoAtualizacao
from servidores.models.historico_status import HistoricoStatus
from servidores.models.servidor import Servidor

__all__ = [
    "HistoricoAtualizacao",
    "HistoricoStatus",
    "Servidor",
]
