# --- Local application imports ---
from .forestacion_exception import ForestacionException

class PersistenciaException(ForestacionException):
    """Excepción lanzada cuando ocurre un error al leer o escribir en disco."""

    def __init__(self, message: str, original_exception: Exception = None):
        """Inicializa la excepción.

        Args:
            message (str): Mensaje descriptivo del error de persistencia.
            original_exception (Exception, optional): La excepción original
                capturada (ej. FileNotFoundError, IOError) para trazabilidad.
                Defaults to None.
        """
        super().__init__(f"Error de persistencia: {message}", str(original_exception))
