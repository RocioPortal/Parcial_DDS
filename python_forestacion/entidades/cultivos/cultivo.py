# --- Standard library imports ---
from abc import ABC

class Cultivo(ABC):
    """Clase base abstracta para todos los cultivos del sistema.

    Define las propiedades comunes a cualquier tipo de cultivo, como
    ID, superficie que ocupa y agua almacenada.
    """
    _id_counter = 0

    def __init__(self, superficie: float, agua: int):
        """Inicializa un nuevo cultivo.

        Args:
            superficie (float): La superficie en m² que ocupa el cultivo.
            agua (int): La cantidad inicial de agua en litros.
        """
        Cultivo._id_counter += 1
        self._id = Cultivo._id_counter
        self._superficie = superficie
        self._agua = agua

    def get_id(self) -> int:
        """Retorna el ID único del cultivo."""
        return self._id

    def get_superficie(self) -> float:
        """Retorna la superficie que ocupa el cultivo."""
        return self._superficie

    def get_agua(self) -> int:
        """Retorna la cantidad de agua almacenada por el cultivo."""
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua almacenada.

        Args:
            agua (int): La nueva cantidad de agua en litros.

        Raises:
            ValueError: Si la cantidad de agua es negativa.
        """
        if agua < 0:
            raise ValueError("La cantidad de agua no puede ser negativa.")
        self._agua = agua
