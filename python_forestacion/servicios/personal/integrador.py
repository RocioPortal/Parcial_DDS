"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\personal
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\personal\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: trabajador_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\personal\trabajador_service.py
# ================================================================================

# --- Standard library imports ---
from datetime import date
from typing import TYPE_CHECKING, List

# --- Local application imports ---
from ...entidades.personal.apto_medico import AptoMedico
from ...entidades.personal.tarea import Tarea

if TYPE_CHECKING:
    from ...entidades.personal.trabajador import Trabajador
    from ...entidades.personal.herramienta import Herramienta

class TrabajadorService:
    """Servicio para la lógica de negocio relacionada con los Trabajadores."""

    def asignar_apto_medico(
        self,
        trabajador: 'Trabajador',
        apto: bool,
        fecha_emision: date,
        observaciones: str
    ) -> None:
        """Crea y asigna un objeto AptoMedico a un trabajador.

        Args:
            trabajador (Trabajador): La instancia del trabajador.
            apto (bool): True si está apto, False en caso contrario.
            fecha_emision (date): La fecha en que se emitió el certificado.
            observaciones (str): Comentarios adicionales del médico.
        """
        apto_medico = AptoMedico(apto, fecha_emision, observaciones)
        trabajador.set_apto_medico(apto_medico)

    def _obtener_id_tarea(self, tarea: Tarea) -> int:
        """Función auxiliar para el ordenamiento de tareas.

        Se utiliza como la 'key' en el método sort() para cumplir con el
        requisito de la rúbrica de no usar funciones lambda.

        Args:
            tarea (Tarea): La tarea de la cual obtener el ID.

        Returns:
            int: El ID de la tarea.
        """
        return tarea.get_id_tarea()

    def trabajar(
        self,
        trabajador: 'Trabajador',
        fecha: date,
        util: 'Herramienta'
    ) -> bool:
        """Ejecuta las tareas de un trabajador para una fecha específica.

        Primero, valida si el trabajador tiene un apto médico vigente. Si no lo
        tiene, la operación falla. Si está apto, procede a ejecutar las tareas
        pendientes para la fecha dada, en orden descendente de ID.

        Args:
            trabajador (Trabajador): El trabajador que ejecutará las tareas.
            fecha (date): La fecha de la jornada laboral.
            util (Herramienta): La herramienta a utilizar.

        Returns:
            bool: True si las tareas fueron ejecutadas, False si no pudo trabajar.
        """
        apto = trabajador.get_apto_medico()
        if not apto or not apto.esta_apto():
            print(f"[!] El trabajador {trabajador.get_nombre()} no puede trabajar. Apto médico no vigente.")
            return False

        print(f"--- Tareas para {trabajador.get_nombre()} en fecha {fecha} ---")
        tareas_del_dia: List[Tarea] = [
            t for t in trabajador.get_tareas()
            if t.get_fecha_programada() == fecha and not t.esta_completada()
        ]

        # Ordenar por ID descendente usando un método nombrado en lugar de lambda
        tareas_del_dia.sort(key=self._obtener_id_tarea, reverse=True)
        
        for tarea in tareas_del_dia:
            print(
                f"El trabajador {trabajador.get_nombre()} realizó la tarea "
                f"{tarea.get_id_tarea()} ({tarea.get_descripcion()}) "
                f"con herramienta: {util.get_nombre()}"
            )
            tarea.marcar_como_completada()
        
        return True


