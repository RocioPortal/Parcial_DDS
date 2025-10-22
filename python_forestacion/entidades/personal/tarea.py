# --- Standard library imports ---
from datetime import date

class Tarea:
    """Entidad que representa una tarea a realizar por un trabajador.

    Define una acción específica con un ID, una descripción y una fecha
    programada. También mantiene un estado para saber si ha sido completada.
    """
    def __init__(self, id_tarea: int, fecha_programada: date, descripcion: str):
        """Inicializa una nueva instancia de Tarea.

        Args:
            id_tarea (int): El identificador único de la tarea.
            fecha_programada (date): La fecha en que la tarea debe ser ejecutada.
            descripcion (str): Una breve descripción de la tarea.
        """
        self._id_tarea = id_tarea
        self._fecha_programada = fecha_programada
        self._descripcion = descripcion
        self._completada = False  # Las tareas siempre inician como pendientes

    def get_id_tarea(self) -> int:
        """Retorna el ID único de la tarea.

        Returns:
            int: El ID de la tarea.
        """
        return self._id_tarea

    def get_fecha_programada(self) -> date:
        """Retorna la fecha programada para la tarea.

        Returns:
            date: La fecha de ejecución.
        """
        return self._fecha_programada

    def get_descripcion(self) -> str:
        """Retorna la descripción de la tarea.

        Returns:
            str: La descripción.
        """
        return self._descripcion

    def esta_completada(self) -> bool:
        """Verifica si la tarea ha sido completada.

        Returns:
            bool: True si está completada, False si está pendiente.
        """
        return self._completada

    def marcar_como_completada(self) -> None:
        """Marca la tarea como completada."""
        self._completada = True

