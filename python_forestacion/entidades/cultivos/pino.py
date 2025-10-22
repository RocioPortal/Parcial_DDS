# --- Local application imports ---
from .arbol import Arbol
from ...constantes import SUPERFICIE_PINO, AGUA_INICIAL_PINO, ALTURA_INICIAL_ARBOL

class Pino(Arbol):
    """Entidad que representa un cultivo de Pino."""
    def __init__(self, variedad: str):
        """Inicializa un nuevo Pino.

        Args:
            variedad (str): La variedad del pino (ej. "Parana", "Elliott").
        """
        super().__init__(SUPERFICIE_PINO, AGUA_INICIAL_PINO, ALTURA_INICIAL_ARBOL)
        self._variedad = variedad

    def get_variedad(self) -> str:
        """Retorna la variedad del pino."""
        return self._variedad
