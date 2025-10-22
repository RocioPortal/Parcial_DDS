"""
Este módulo define clases de eventos específicas para los sensores.

En una implementación más compleja, en lugar de notificar un simple 'float',
el observable notificaría una instancia de 'EventoSensor', que podría contener
más contexto sobre la lectura.
"""

# --- Standard library imports ---
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class EventoSensor:
    """
    Representa un evento generado por un sensor ambiental.

    Attributes:
        valor (float): La lectura numérica del sensor.
        unidad (str): La unidad de medida (ej. '°C', '%').
        timestamp (datetime): El momento exacto en que se tomó la lectura.
    """
    valor: float
    unidad: str
    timestamp: datetime
