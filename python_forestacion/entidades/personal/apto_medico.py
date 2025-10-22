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

