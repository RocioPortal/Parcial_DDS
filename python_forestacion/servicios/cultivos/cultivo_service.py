# --- Standard library imports ---
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
from ...patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo

class CultivoService(ABC):
    """Servicio base abstracto para operaciones de negocio sobre cultivos.

    Esta clase aplica el patrón Strategy al delegar el algoritmo de absorción
    de agua a un objeto de estrategia que se inyecta en el constructor.
    """

    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy):
        """Inicializa el servicio con una estrategia de absorción específica.

        Args:
            estrategia_absorcion (AbsorcionAguaStrategy): Una instancia de una
                estrategia concreta que define cómo el cultivo absorberá agua.
                Esto es un ejemplo de Inyección de Dependencias.
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(self, cultivo: 'Cultivo') -> int:
        """Calcula y aplica la absorción de agua delegando en la estrategia.

        Args:
            cultivo (Cultivo): La instancia del cultivo que va a absorber agua.

        Returns:
            int: La cantidad de agua en litros que fue absorbida.
        """
        # Simulamos datos ambientales para pasar a la estrategia
        temperatura_actual = 15.0
        humedad_actual = 40.0

        # Delegación de la lógica al objeto Strategy
        agua_absorvida = self._estrategia_absorcion.calcular_absorcion(
            date.today(), temperatura_actual, humedad_actual, cultivo
        )
        cultivo.set_agua(cultivo.get_agua() + agua_absorvida)
        print(f"  -> Cultivo ID {cultivo.get_id()} absorbió {agua_absorvida}L de agua.")
        return agua_absorvida

    @abstractmethod
    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """Muestra los datos base comunes a todos los cultivos.

        Las clases hijas deben extender este método para añadir información específica.

        Args:
            cultivo (Cultivo): La instancia del cultivo a mostrar.
        """
        print(f"Cultivo: {cultivo.__class__.__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        print(f"ID: {cultivo.get_id()}")
