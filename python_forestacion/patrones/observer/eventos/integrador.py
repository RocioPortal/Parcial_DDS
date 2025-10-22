"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: evento_plantacion.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos\evento_plantacion.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/3: evento_sensor.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos\evento_sensor.py
# ================================================================================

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


