# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .cultivo_service import CultivoService
from ...patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from ...constantes import ABSORCION_CONSTANTE_ZANAHORIA

if TYPE_CHECKING:
    from ...entidades.cultivos.zanahoria import Zanahoria

class ZanahoriaService(CultivoService):
    """Servicio específico para la lógica de negocio de las Zanahorias."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción constante."""
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_ZANAHORIA))

    def mostrar_datos(self, zanahoria: 'Zanahoria') -> None:
        """Muestra los datos completos de una Zanahoria.

        Args:
            zanahoria (Zanahoria): La instancia de la zanahoria a mostrar.
        """
        super().mostrar_datos(zanahoria)
        print(f"Es Baby Carrot: {'Sí' if zanahoria.es_baby_carrot() else 'No'}")
