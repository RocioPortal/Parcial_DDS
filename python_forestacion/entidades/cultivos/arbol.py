# --- Standard library imports ---
from abc import ABC

# --- Local application imports ---
from .cultivo import Cultivo

class Arbol(Cultivo, ABC):
    """Clase base abstracta para cultivos de tipo Arbol.

    Añade la propiedad 'altura' a las características de un cultivo,
    representando plantas leñosas con un solo tronco principal.
    Hereda de la clase base Cultivo.
    """
    def __init__(self, superficie: float, agua: int, altura: float):
        """Inicializa un nuevo árbol.

        Args:
            superficie (float): La superficie en m² que ocupa el árbol.
            agua (int): La cantidad inicial de agua en litros.
            altura (float): La altura inicial del árbol en metros.
        """
        super().__init__(superficie, agua)
        self._altura = altura

    def get_altura(self) -> float:
        """Retorna la altura actual del árbol.

        Returns:
            float: La altura del árbol en metros.
        """
        return self._altura

    def set_altura(self, altura: float) -> None:
        """Establece la altura del árbol.

        Args:
            altura (float): La nueva altura en metros.

        Raises:
            ValueError: Si la altura proporcionada es un valor negativo.
        """
        if altura < 0:
            raise ValueError("La altura no puede ser negativa.")
        self._altura = altura

