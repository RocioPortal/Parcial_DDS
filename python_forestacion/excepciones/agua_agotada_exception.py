# --- Local application imports ---
from .forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente agua para realizar una operación de riego."""

    def __init__(self, requerida: int, disponible: int):
        """Inicializa la excepción.

        Args:
            requerida (int): La cantidad de agua que se necesitaba.
            disponible (int): La cantidad de agua que había disponible.
        """
        msg = f"Agua agotada. Requerida: {requerida}L, Disponible: {disponible}L."
        super().__init__(msg)
