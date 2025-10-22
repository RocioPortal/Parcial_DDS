# --- Standard library imports ---
from abc import ABC

# --- Local application imports ---
from .cultivo import Cultivo

class Hortaliza(Cultivo, ABC):
    """Clase base abstracta para cultivos de tipo Hortaliza.

    Añade la propiedad 'requiere_invernadero' a las características
    de un cultivo.
    """
    def __init__(self, superficie: float, agua: int, requiere_invernadero: bool):
        """Inicializa una nueva hortaliza.

        Args:
            superficie (float): La superficie en m² que ocupa la hortaliza.
            agua (int): La cantidad inicial de agua en litros.
            requiere_invernadero (bool): True si necesita invernadero, False si no.
        """
        super().__init__(superficie, agua)
        self._requiere_invernadero = requiere_invernadero

    def requiere_invernadero(self) -> bool:
        """Retorna True si la hortaliza requiere invernadero."""
        return self._requiere_invernadero
