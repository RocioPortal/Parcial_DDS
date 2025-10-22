# --- Local application imports ---
from .forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente superficie para plantar."""

    def __init__(self, requerida: float, disponible: float):
        """Inicializa la excepción.

        Args:
            requerida (float): La superficie que se intentó ocupar.
            disponible (float): La superficie que realmente quedaba.
        """
        msg = f"No hay superficie suficiente. Requerida: {requerida:.2f} m², Disponible: {disponible:.2f} m²."
        super().__init__(msg)
        self._requerida = requerida
        self._disponible = disponible

    def get_superficie_requerida(self) -> float:
        """Retorna la superficie que era requerida para la operación.

        Returns:
            float: Superficie requerida en metros cuadrados.
        """
        return self._requerida

    def get_superficie_disponible(self) -> float:
        """Retorna la superficie que estaba disponible en ese momento.

        Returns:
            float: Superficie disponible en metros cuadrados.
        """
        return self._disponible
