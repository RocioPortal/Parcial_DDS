# --- Standard library imports ---
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
from ..absorcion_agua_strategy import AbsorcionAguaStrategy

if TYPE_CHECKING:
    from ....entidades.cultivos.cultivo import Cultivo

class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """Una estrategia concreta: aplica una cantidad de absorción de agua constante.

    Ideal para cultivos como las hortalizas, que no tienen una variación
    significativa de consumo de agua por estación.
    """
    def __init__(self, cantidad_constante: int):
        """Inicializa la estrategia con un valor de absorción fijo.

        Args:
            cantidad_constante (int): La cantidad de litros que se absorberán siempre.

        Raises:
            ValueError: Si la cantidad es negativa.
        """
        if cantidad_constante < 0:
            raise ValueError("La cantidad constante no puede ser negativa.")
        self._cantidad = cantidad_constante

    def calcular_absorcion(self, fecha: date, temperatura: float, humedad: float, cultivo: 'Cultivo') -> int:
        """Retorna el valor constante definido en el constructor.

        Ignora los parámetros de fecha, temperatura y humedad, ya que la
        absorción es siempre la misma.

        Returns:
            int: La cantidad de agua constante a absorber.
        """
        return self._cantidad
