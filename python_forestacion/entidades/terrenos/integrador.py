"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\plantacion.py
# ================================================================================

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



# ================================================================================
# ARCHIVO 3/4: registro_forestal.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\registro_forestal.py
# ================================================================================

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



# ================================================================================
# ARCHIVO 4/4: tierra.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\tierra.py
# ================================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING

# Usado para evitar importaciones circulares en el chequeo de tipos
if TYPE_CHECKING:
    from .plantacion import Plantacion

class Tierra:
    """Entidad que representa un terreno físico con su información catastral.

    Esta clase actúa como un objeto de dominio puro (DTO), conteniendo
    los datos fundamentales de una propiedad, como su padrón, superficie
    y domicilio. Además, mantiene una referencia a la plantación asociada.
    """
    def __init__(self, id_padron_catastral: int, superficie: float, domicilio: str):
        """Inicializa una nueva instancia de Tierra.

        Args:
            id_padron_catastral (int): El número único del padrón catastral.
            superficie (float): La superficie total del terreno en metros cuadrados.
            domicilio (str): La dirección o ubicación del terreno.

        Raises:
            ValueError: Si la superficie es menor o igual a cero.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser un valor positivo.")
        
        self._id_padron_catastral = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca: 'Plantacion' = None

    def get_id_padron_catastral(self) -> int:
        """Retorna el ID del padrón catastral del terreno.

        Returns:
            int: El número de padrón catastral.
        """
        return self._id_padron_catastral

    def get_superficie(self) -> float:
        """Retorna la superficie total del terreno.

        Returns:
            float: La superficie en metros cuadrados.
        """
        return self._superficie

    def get_domicilio(self) -> str:
        """Retorna el domicilio de ubicación del terreno.

        Returns:
            str: La dirección del terreno.
        """
        return self._domicilio

    def get_finca(self) -> 'Plantacion':
        """Retorna la instancia de la plantación asociada a este terreno.

        Returns:
            Plantacion: El objeto plantación (finca) vinculado.
        """
        return self._finca

    def set_finca(self, finca: 'Plantacion') -> None:
        """Asocia una plantación (finca) a este terreno.

        Args:
            finca (Plantacion): La instancia de la plantación a vincular.
        """
        self._finca = finca



