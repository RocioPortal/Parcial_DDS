# --- Local application imports ---
from .hortaliza import Hortaliza
from ...constantes import SUPERFICIE_ZANAHORIA, AGUA_INICIAL_ZANAHORIA

class Zanahoria(Hortaliza):
    """Entidad que representa un cultivo de Zanahoria."""
    def __init__(self, es_baby: bool):
        """Inicializa una nueva Zanahoria.

        Args:
            es_baby (bool): True si es de tipo "baby carrot".
        """
        super().__init__(
            superficie=SUPERFICIE_ZANAHORIA,
            agua=AGUA_INICIAL_ZANAHORIA,
            requiere_invernadero=False
        )
        self._es_baby = es_baby

    def es_baby_carrot(self) -> bool:
        """Retorna True si la zanahoria es de tipo "baby carrot"."""
        return self._es_baby
