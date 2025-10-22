# --- Local application imports ---
from .hortaliza import Hortaliza
from ...constantes import SUPERFICIE_LECHUGA, AGUA_INICIAL_LECHUGA

class Lechuga(Hortaliza):
    """Entidad que representa un cultivo de Lechuga."""
    def __init__(self, variedad: str):
        """Inicializa una nueva Lechuga.

        Args:
            variedad (str): La variedad de la lechuga (ej. "Crespa").
        """
        super().__init__(
            superficie=SUPERFICIE_LECHUGA,
            agua=AGUA_INICIAL_LECHUGA,
            requiere_invernadero=True
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """Retorna la variedad de la lechuga."""
        return self._variedad
