"""
Este módulo define clases de eventos específicas para la plantación.

Por ejemplo, la plantación podría ser un 'Observable' que notifica
eventos como 'AGUA_AGOTADA' o 'COSECHA_INICIADA' a otros sistemas.
"""

# --- Standard library imports ---
from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ....entidades.terrenos.plantacion import Plantacion

@dataclass(frozen=True)
class EventoPlantacion:
    """
    Representa un evento significativo que ocurre en una plantación.

    Attributes:
        tipo_evento (str): El nombre del evento (ej. "RIEGO_COMPLETADO").
        plantacion (Plantacion): La instancia de la plantación donde ocurrió.
        timestamp (datetime): El momento exacto del evento.
    """
    tipo_evento: str
    plantacion: 'Plantacion'
    timestamp: datetime
