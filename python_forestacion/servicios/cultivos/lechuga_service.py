# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .cultivo_service import CultivoService
from ...patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from ...constantes import ABSORCION_CONSTANTE_LECHUGA

if TYPE_CHECKING:
    from ...entidades.cultivos.lechuga import Lechuga

class LechugaService(CultivoService):
    """Servicio específico para la lógica de negocio de las Lechugas."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción constante."""
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_LECHUGA))

    def mostrar_datos(self, lechuga: 'Lechuga') -> None:
        """Muestra los datos completos de una Lechuga.

        Args:
            lechuga (Lechuga): La instancia de la lechuga a mostrar.
        """
        super().mostrar_datos(lechuga)
        print(f"Variedad: {lechuga.get_variedad()}")
        print(f"Requiere Invernadero: {'Sí' if lechuga.requiere_invernadero() else 'No'}")
