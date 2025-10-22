"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: absorcion_constante_strategy.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl\absorcion_constante_strategy.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/3: absorcion_seasonal_strategy.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl\absorcion_seasonal_strategy.py
# ================================================================================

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


