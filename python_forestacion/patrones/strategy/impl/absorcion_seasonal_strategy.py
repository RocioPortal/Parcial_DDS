# --- Standard library imports ---
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
from ..absorcion_agua_strategy import AbsorcionAguaStrategy
from ....constantes import (
    MES_INICIO_VERANO,
    MES_FIN_VERANO,
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO
)

if TYPE_CHECKING:
    from ....entidades.cultivos.cultivo import Cultivo

class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """Una estrategia concreta: la absorción de agua varía según la estación (verano/invierno).

    Ideal para cultivos arbóreos que tienen diferentes necesidades hídricas
    a lo largo del año.
    """
    def calcular_absorcion(self, fecha: date, temperatura: float, humedad: float, cultivo: 'Cultivo') -> int:
        """Calcula la absorción basándose en el mes actual.

        Utiliza constantes para definir los meses de verano y las cantidades
        de absorción correspondientes.

        Returns:
            int: La cantidad de agua absorbida según la estación.
        """
        mes = fecha.month
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return ABSORCION_SEASONAL_VERANO
        else:
            return ABSORCION_SEASONAL_INVIERNO
