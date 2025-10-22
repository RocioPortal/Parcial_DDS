# --- Standard library imports ---
from typing import TYPE_CHECKING

# Usado para evitar importaciones circulares en el chequeo de tipos
if TYPE_CHECKING:
    from .plantacion import Plantacion

class Tierra:
    """Entidad que representa un terreno físico con su información catastral.

    Esta clase actúa como un objeto de dominio puro (DTO), conteniendo
    los datos fundamentales de una propiedad, como su padrón, superficie
    y domicilio. Además, mantiene una referencia a la plantación asociada.
    """
    def __init__(self, id_padron_catastral: int, superficie: float, domicilio: str):
        """Inicializa una nueva instancia de Tierra.

        Args:
            id_padron_catastral (int): El número único del padrón catastral.
            superficie (float): La superficie total del terreno en metros cuadrados.
            domicilio (str): La dirección o ubicación del terreno.

        Raises:
            ValueError: Si la superficie es menor o igual a cero.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser un valor positivo.")
        
        self._id_padron_catastral = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca: 'Plantacion' = None

    def get_id_padron_catastral(self) -> int:
        """Retorna el ID del padrón catastral del terreno.

        Returns:
            int: El número de padrón catastral.
        """
        return self._id_padron_catastral

    def get_superficie(self) -> float:
        """Retorna la superficie total del terreno.

        Returns:
            float: La superficie en metros cuadrados.
        """
        return self._superficie

    def get_domicilio(self) -> str:
        """Retorna el domicilio de ubicación del terreno.

        Returns:
            str: La dirección del terreno.
        """
        return self._domicilio

    def get_finca(self) -> 'Plantacion':
        """Retorna la instancia de la plantación asociada a este terreno.

        Returns:
            Plantacion: El objeto plantación (finca) vinculado.
        """
        return self._finca

    def set_finca(self, finca: 'Plantacion') -> None:
        """Asocia una plantación (finca) a este terreno.

        Args:
            finca (Plantacion): La instancia de la plantación a vincular.
        """
        self._finca = finca

