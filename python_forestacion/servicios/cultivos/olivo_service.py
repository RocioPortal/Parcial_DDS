# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .arbol_service import ArbolService
from ...patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy

if TYPE_CHECKING:
    from ...entidades.cultivos.olivo import Olivo

class OlivoService(ArbolService):
    """Servicio específico para la lógica de negocio de los Olivos."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción estacional."""
        super().__init__(AbsorcionSeasonalStrategy())

    def mostrar_datos(self, olivo: 'Olivo') -> None:
        """Muestra los datos completos de un Olivo, incluyendo su tipo de aceituna.

        Args:
            olivo (Olivo): La instancia del olivo a mostrar.
        """
        super().mostrar_datos(olivo)
        print(f"Tipo de aceituna: {olivo.get_tipo_aceituna().name}")
