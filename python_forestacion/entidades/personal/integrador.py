"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/5: apto_medico.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\apto_medico.py
# ================================================================================

# --- Standard library imports ---
from datetime import date
from typing import Optional

class AptoMedico:
    """Entidad que representa la certificación de aptitud médica de un trabajador.

    Este es un objeto de valor que contiene la información sobre si un
    trabajador está médicamente apto para realizar sus tareas, la fecha
    de emisión del certificado y posibles observaciones.
    """
    def __init__(self, apto: bool, fecha_emision: date, observaciones: Optional[str] = None):
        """Inicializa una nueva instancia de AptoMedico.

        Args:
            apto (bool): True si el trabajador está apto, False en caso contrario.
            fecha_emision (date): La fecha en que se emitió el certificado.
            observaciones (Optional[str], optional): Comentarios o notas
                adicionales del médico. Defaults to None.
        """
        self._apto = apto
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones

    def esta_apto(self) -> bool:
        """Verifica si el certificado indica que el trabajador está apto.

        Returns:
            bool: True si está apto, False en caso contrario.
        """
        return self._apto

    def get_fecha_emision(self) -> date:
        """Retorna la fecha de emisión del certificado.

        Returns:
            date: La fecha de emisión.
        """
        return self._fecha_emision

    def get_observaciones(self) -> Optional[str]:
        """Retorna las observaciones médicas, si existen.

        Returns:
            Optional[str]: Las observaciones como una cadena de texto, o None.
        """
        return self._observaciones



# ================================================================================
# ARCHIVO 3/5: herramienta.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\herramienta.py
# ================================================================================

class Herramienta:
    """Entidad que representa una herramienta de trabajo.

    Contiene información básica sobre una herramienta, incluyendo su ID,
    nombre y si posee una certificación de Higiene y Seguridad (H&S).
    """
    def __init__(self, id_herramienta: int, nombre: str, certificado_hys: bool):
        """Inicializa una nueva instancia de Herramienta.

        Args:
            id_herramienta (int): El identificador único de la herramienta.
            nombre (str): El nombre de la herramienta (ej. "Pala", "Tractor").
            certificado_hys (bool): True si la herramienta tiene certificación H&S.
        """
        self._id_herramienta = id_herramienta
        self._nombre = nombre
        self._certificado_hys = certificado_hys

    def get_id_herramienta(self) -> int:
        """Retorna el ID único de la herramienta.

        Returns:
            int: El ID de la herramienta.
        """
        return self._id_herramienta

    def get_nombre(self) -> str:
        """Retorna el nombre de la herramienta.

        Returns:
            str: El nombre de la herramienta.
        """
        return self._nombre

    def tiene_certificado(self) -> bool:
        """Verifica si la herramienta cuenta con certificación de H&S.

        Returns:
            bool: True si está certificada, False en caso contrario.
        """
        return self._certificado_hys



# ================================================================================
# ARCHIVO 4/5: tarea.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\tarea.py
# ================================================================================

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



# ================================================================================
# ARCHIVO 5/5: trabajador.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\trabajador.py
# ================================================================================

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



