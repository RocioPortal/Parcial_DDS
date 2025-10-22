# --- Local application imports ---
from .arbol import Arbol
from .tipo_aceituna import TipoAceituna
from ...constantes import SUPERFICIE_OLIVO, AGUA_INICIAL_OLIVO, ALTURA_INICIAL_OLIVO

class Olivo(Arbol):
    """Entidad que representa un cultivo de Olivo."""
    def __init__(self, tipo_aceituna: TipoAceituna):
        """Inicializa un nuevo Olivo.

        Args:
            tipo_aceituna (TipoAceituna): El tipo de aceituna del olivo.
        """
        super().__init__(
            superficie=SUPERFICIE_OLIVO,
            agua=AGUA_INICIAL_OLIVO,
            altura=ALTURA_INICIAL_OLIVO
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """Retorna el tipo de aceituna del olivo."""
        return self._tipo_aceituna
