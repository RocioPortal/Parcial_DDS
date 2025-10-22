"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: absorcion_agua_strategy.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\absorcion_agua_strategy.py
# ================================================================================

# --- Standard library imports ---
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo

class AbsorcionAguaStrategy(ABC):
    """La interfaz Strategy para los algoritmos de absorción de agua.

    Declara la operación común a todas las estrategias soportadas. El contexto
    (CultivoService) usa esta interfaz para llamar al algoritmo definido por
    una estrategia concreta.
    """
    @abstractmethod
    def calcular_absorcion(self, fecha: date, temperatura: float, humedad: float, cultivo: 'Cultivo') -> int:
        """Define el esqueleto del algoritmo de cálculo de absorción.

        Args:
            fecha (date): La fecha actual para cálculos estacionales.
            temperatura (float): La temperatura actual del ambiente.
            humedad (float): La humedad actual del ambiente.
            cultivo (Cultivo): La instancia del cultivo que absorbe el agua.

        Returns:
            int: La cantidad de agua absorbida en litros.
        """
        pass


