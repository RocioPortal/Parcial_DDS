# --- Standard library imports ---
from typing import List, TYPE_CHECKING

# Usado para evitar importaciones circulares en el chequeo de tipos
if TYPE_CHECKING:
    from ..cultivos.cultivo import Cultivo
    from ..personal.trabajador import Trabajador

class Plantacion:
    """Entidad que representa una plantación dentro de un terreno.

    Contiene los cultivos, los trabajadores asignados y gestiona los recursos
    como el agua disponible. Actúa como el contenedor principal para las
    operaciones agrícolas.
    """
    def __init__(self, nombre: str, superficie: float, agua: int):
        """Inicializa una nueva instancia de Plantacion.

        Args:
            nombre (str): El nombre identificatorio de la plantación.
            superficie (float): La superficie total disponible en metros cuadrados.
            agua (int): La cantidad inicial de agua en litros.
        """
        self._nombre = nombre
        self._superficie_total = superficie
        self._agua_disponible = agua
        self._cultivos: List['Cultivo'] = []
        self._trabajadores: List['Trabajador'] = []

    def get_nombre(self) -> str:
        """Retorna el nombre de la plantación.

        Returns:
            str: El nombre de la plantación.
        """
        return self._nombre

    def get_superficie_total(self) -> float:
        """Retorna la superficie total de la plantación.

        Returns:
            float: La superficie en metros cuadrados.
        """
        return self._superficie_total

    def get_agua_disponible(self) -> int:
        """Retorna la cantidad de agua disponible en la plantación.

        Returns:
            int: El agua disponible en litros.
        """
        return self._agua_disponible

    def set_agua_disponible(self, agua: int) -> None:
        """Establece la cantidad de agua disponible.

        Args:
            agua (int): La nueva cantidad de agua en litros.

        Raises:
            ValueError: Si la cantidad de agua es negativa.
        """
        if agua < 0:
            raise ValueError("El agua disponible no puede ser negativa.")
        self._agua_disponible = agua

    def get_cultivos(self) -> List['Cultivo']:
        """Retorna una copia de la lista de cultivos.

        Implementa una copia defensiva para evitar que la lista interna
        sea modificada desde fuera de la clase, protegiendo la encapsulación.

        Returns:
            List['Cultivo']: Una copia de la lista de cultivos.
        """
        return self._cultivos.copy()

    def get_trabajadores(self) -> List['Trabajador']:
        """Retorna una copia de la lista de trabajadores asignados.

        Implementa una copia defensiva para proteger la encapsulación.

        Returns:
            List['Trabajador']: Una copia de la lista de trabajadores.
        """
        return self._trabajadores.copy()

    def set_trabajadores(self, trabajadores: List['Trabajador']) -> None:
        """Establece la lista de trabajadores para la plantación.

        Args:
            trabajadores (List['Trabajador']): La lista de trabajadores a asignar.
        """
        self._trabajadores = trabajadores

    def agregar_cultivo(self, cultivo: 'Cultivo') -> None:
        """Añade un cultivo a la plantación.

        Args:
            cultivo (Cultivo): La instancia del cultivo a agregar.
        """
        self._cultivos.append(cultivo)
    
    def remover_cultivos(self, cultivos_a_remover: List['Cultivo']) -> None:
        """Remueve una lista de cultivos de la plantación (ej. durante la cosecha).

        Args:
            cultivos_a_remover (List['Cultivo']): Lista de instancias de cultivos a eliminar.
        """
        self._cultivos = [c for c in self._cultivos if c not in cultivos_a_remover]

