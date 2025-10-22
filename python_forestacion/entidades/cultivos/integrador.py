"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 9
"""

# ================================================================================
# ARCHIVO 1/9: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/9: arbol.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\arbol.py
# ================================================================================

# --- Standard library imports ---
from abc import ABC

# --- Local application imports ---
from .cultivo import Cultivo

class Arbol(Cultivo, ABC):
    """Clase base abstracta para cultivos de tipo Arbol.

    Añade la propiedad 'altura' a las características de un cultivo,
    representando plantas leñosas con un solo tronco principal.
    Hereda de la clase base Cultivo.
    """
    def __init__(self, superficie: float, agua: int, altura: float):
        """Inicializa un nuevo árbol.

        Args:
            superficie (float): La superficie en m² que ocupa el árbol.
            agua (int): La cantidad inicial de agua en litros.
            altura (float): La altura inicial del árbol en metros.
        """
        super().__init__(superficie, agua)
        self._altura = altura

    def get_altura(self) -> float:
        """Retorna la altura actual del árbol.

        Returns:
            float: La altura del árbol en metros.
        """
        return self._altura

    def set_altura(self, altura: float) -> None:
        """Establece la altura del árbol.

        Args:
            altura (float): La nueva altura en metros.

        Raises:
            ValueError: Si la altura proporcionada es un valor negativo.
        """
        if altura < 0:
            raise ValueError("La altura no puede ser negativa.")
        self._altura = altura



# ================================================================================
# ARCHIVO 3/9: cultivo.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\cultivo.py
# ================================================================================

# --- Standard library imports ---
from abc import ABC

class Cultivo(ABC):
    """Clase base abstracta para todos los cultivos del sistema.

    Define las propiedades comunes a cualquier tipo de cultivo, como
    ID, superficie que ocupa y agua almacenada.
    """
    _id_counter = 0

    def __init__(self, superficie: float, agua: int):
        """Inicializa un nuevo cultivo.

        Args:
            superficie (float): La superficie en m² que ocupa el cultivo.
            agua (int): La cantidad inicial de agua en litros.
        """
        Cultivo._id_counter += 1
        self._id = Cultivo._id_counter
        self._superficie = superficie
        self._agua = agua

    def get_id(self) -> int:
        """Retorna el ID único del cultivo."""
        return self._id

    def get_superficie(self) -> float:
        """Retorna la superficie que ocupa el cultivo."""
        return self._superficie

    def get_agua(self) -> int:
        """Retorna la cantidad de agua almacenada por el cultivo."""
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua almacenada.

        Args:
            agua (int): La nueva cantidad de agua en litros.

        Raises:
            ValueError: Si la cantidad de agua es negativa.
        """
        if agua < 0:
            raise ValueError("La cantidad de agua no puede ser negativa.")
        self._agua = agua


# ================================================================================
# ARCHIVO 4/9: hortaliza.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\hortaliza.py
# ================================================================================

# --- Standard library imports ---
from abc import ABC

# --- Local application imports ---
from .cultivo import Cultivo

class Hortaliza(Cultivo, ABC):
    """Clase base abstracta para cultivos de tipo Hortaliza.

    Añade la propiedad 'requiere_invernadero' a las características
    de un cultivo.
    """
    def __init__(self, superficie: float, agua: int, requiere_invernadero: bool):
        """Inicializa una nueva hortaliza.

        Args:
            superficie (float): La superficie en m² que ocupa la hortaliza.
            agua (int): La cantidad inicial de agua en litros.
            requiere_invernadero (bool): True si necesita invernadero, False si no.
        """
        super().__init__(superficie, agua)
        self._requiere_invernadero = requiere_invernadero

    def requiere_invernadero(self) -> bool:
        """Retorna True si la hortaliza requiere invernadero."""
        return self._requiere_invernadero


# ================================================================================
# ARCHIVO 5/9: lechuga.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\lechuga.py
# ================================================================================

# --- Local application imports ---
from .hortaliza import Hortaliza
from ...constantes import SUPERFICIE_LECHUGA, AGUA_INICIAL_LECHUGA

class Lechuga(Hortaliza):
    """Entidad que representa un cultivo de Lechuga."""
    def __init__(self, variedad: str):
        """Inicializa una nueva Lechuga.

        Args:
            variedad (str): La variedad de la lechuga (ej. "Crespa").
        """
        super().__init__(
            superficie=SUPERFICIE_LECHUGA,
            agua=AGUA_INICIAL_LECHUGA,
            requiere_invernadero=True
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """Retorna la variedad de la lechuga."""
        return self._variedad


# ================================================================================
# ARCHIVO 6/9: olivo.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\olivo.py
# ================================================================================

# --- Local application imports ---
from .arbol import Arbol
from .tipo_aceituna import TipoAceituna
from ...constantes import SUPERFICIE_OLIVO, AGUA_INICIAL_OLIVO, ALTURA_INICIAL_OLIVO

class Olivo(Arbol):
    """Entidad que representa un cultivo de Olivo."""
    def __init__(self, tipo_aceituna: TipoAceituna):
        """Inicializa un nuevo Olivo.

        Args:
            tipo_aceituna (TipoAceituna): El tipo de aceituna del olivo.
        """
        super().__init__(
            superficie=SUPERFICIE_OLIVO,
            agua=AGUA_INICIAL_OLIVO,
            altura=ALTURA_INICIAL_OLIVO
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """Retorna el tipo de aceituna del olivo."""
        return self._tipo_aceituna


# ================================================================================
# ARCHIVO 7/9: pino.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\pino.py
# ================================================================================

# --- Local application imports ---
from .arbol import Arbol
from ...constantes import SUPERFICIE_PINO, AGUA_INICIAL_PINO, ALTURA_INICIAL_ARBOL

class Pino(Arbol):
    """Entidad que representa un cultivo de Pino."""
    def __init__(self, variedad: str):
        """Inicializa un nuevo Pino.

        Args:
            variedad (str): La variedad del pino (ej. "Parana", "Elliott").
        """
        super().__init__(SUPERFICIE_PINO, AGUA_INICIAL_PINO, ALTURA_INICIAL_ARBOL)
        self._variedad = variedad

    def get_variedad(self) -> str:
        """Retorna la variedad del pino."""
        return self._variedad


# ================================================================================
# ARCHIVO 8/9: tipo_aceituna.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\tipo_aceituna.py
# ================================================================================

# --- Standard library imports ---
from enum import Enum, auto

class TipoAceituna(Enum):
    """Enumera los tipos de aceituna disponibles para los Olivos."""
    ARBEQUINA = auto()
    PICUAL = auto()
    MANZANILLA = auto()


# ================================================================================
# ARCHIVO 9/9: zanahoria.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\zanahoria.py
# ================================================================================

# --- Local application imports ---
from .hortaliza import Hortaliza
from ...constantes import SUPERFICIE_ZANAHORIA, AGUA_INICIAL_ZANAHORIA

class Zanahoria(Hortaliza):
    """Entidad que representa un cultivo de Zanahoria."""
    def __init__(self, es_baby: bool):
        """Inicializa una nueva Zanahoria.

        Args:
            es_baby (bool): True si es de tipo "baby carrot".
        """
        super().__init__(
            superficie=SUPERFICIE_ZANAHORIA,
            agua=AGUA_INICIAL_ZANAHORIA,
            requiere_invernadero=False
        )
        self._es_baby = es_baby

    def es_baby_carrot(self) -> bool:
        """Retorna True si la zanahoria es de tipo "baby carrot"."""
        return self._es_baby


