# --- Standard library imports ---
from typing import List, Optional

# --- Local application imports ---
from .apto_medico import AptoMedico
from .tarea import Tarea

class Trabajador:
    """Entidad que representa a un trabajador de la finca.

    Contiene los datos personales del trabajador, su apto médico y una lista
    de las tareas que tiene asignadas.
    """
    def __init__(self, dni: int, nombre: str, tareas: List[Tarea]):
        """Inicializa una nueva instancia de Trabajador.

        Args:
            dni (int): El Documento Nacional de Identidad del trabajador.
            nombre (str): El nombre completo del trabajador.
            tareas (List[Tarea]): Una lista de objetos Tarea asignados.
        """
        self._dni = dni
        self._nombre = nombre
        # Copia defensiva para proteger la lista original de tareas
        self._tareas = tareas.copy()
        self._apto_medico: Optional[AptoMedico] = None

    def get_dni(self) -> int:
        """Retorna el DNI del trabajador.

        Returns:
            int: El número de documento.
        """
        return self._dni

    def get_nombre(self) -> str:
        """Retorna el nombre completo del trabajador.

        Returns:
            str: El nombre del trabajador.
        """
        return self._nombre

    def get_tareas(self) -> List[Tarea]:
        """Retorna una copia de la lista de tareas asignadas.

        Implementa una copia defensiva para proteger la encapsulación.

        Returns:
            List[Tarea]: Una copia de la lista de tareas.
        """
        return self._tareas.copy()
    
    def get_apto_medico(self) -> Optional[AptoMedico]:
        """Retorna el objeto AptoMedico del trabajador, si existe.

        Returns:
            Optional[AptoMedico]: El apto médico o None si no ha sido asignado.
        """
        return self._apto_medico

    def set_apto_medico(self, apto: AptoMedico) -> None:
        """Asigna o actualiza el apto médico del trabajador.

        Args:
            apto (AptoMedico): La instancia de AptoMedico a asignar.
        """
        self._apto_medico = apto

