# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .arbol_service import ArbolService
from ...patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy

if TYPE_CHECKING:
    from ...entidades.cultivos.pino import Pino

class PinoService(ArbolService):
    """Servicio específico para la lógica de negocio de los Pinos."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción estacional."""
        super().__init__(AbsorcionSeasonalStrategy())

    def mostrar_datos(self, pino: 'Pino') -> None:
        """Muestra los datos completos de un Pino, incluyendo su variedad.

        Args:
            pino (Pino): La instancia del pino a mostrar.
        """
        super().mostrar_datos(pino)
        print(f"Variedad: {pino.get_variedad()}")
