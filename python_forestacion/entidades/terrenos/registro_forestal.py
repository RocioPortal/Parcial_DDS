# --- Local application imports ---
from .tierra import Tierra
from .plantacion import Plantacion

class RegistroForestal:
    """Entidad que representa el registro oficial completo de una finca.

    Este objeto agrupa toda la información relevante de una propiedad,
    vinculando el terreno físico (Tierra), la operación agrícola (Plantacion),
    el propietario y su valor fiscal. Es el objeto principal para la
    persistencia de datos.
    """
    def __init__(
        self,
        id_padron: int,
        tierra: Tierra,
        plantacion: Plantacion,
        propietario: str,
        avaluo: float
    ):
        """Inicializa una nueva instancia de RegistroForestal.

        Args:
            id_padron (int): El ID de padrón catastral que identifica el registro.
            tierra (Tierra): La instancia de Tierra asociada.
            plantacion (Plantacion): La instancia de Plantacion asociada.
            propietario (str): El nombre del propietario de la finca.
            avaluo (float): El avalúo fiscal de la propiedad.
        """
        self._id_padron = id_padron
        self._tierra = tierra
        self._plantacion = plantacion
        self._propietario = propietario
        self._avaluo = avaluo

    def get_id_padron(self) -> int:
        """Retorna el ID del padrón del registro.

        Returns:
            int: El número de padrón.
        """
        return self._id_padron

    def get_tierra(self) -> Tierra:
        """Retorna el objeto Tierra asociado.

        Returns:
            Tierra: La instancia del terreno.
        """
        return self._tierra

    def get_plantacion(self) -> Plantacion:
        """Retorna el objeto Plantacion asociado.

        Returns:
            Plantacion: La instancia de la plantación.
        """
        return self._plantacion

    def get_propietario(self) -> str:
        """Retorna el nombre del propietario.

        Returns:
            str: El nombre del propietario.
        """
        return self._propietario

    def get_avaluo(self) -> float:
        """Retorna el avalúo fiscal.

        Returns:
            float: El valor del avalúo.
        """
        return self._avaluo

