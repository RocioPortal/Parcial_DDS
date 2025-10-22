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
