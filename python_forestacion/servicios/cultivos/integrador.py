"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 8
"""

# ================================================================================
# ARCHIVO 1/8: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/8: arbol_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\arbol_service.py
# ================================================================================

# --- Standard library imports ---
from abc import ABC
from typing import TYPE_CHECKING

# --- Local application imports ---
from .cultivo_service import CultivoService
from ...constantes import CRECIMIENTO_PINO, CRECIMIENTO_OLIVO

if TYPE_CHECKING:
    from ...entidades.cultivos.arbol import Arbol
    from ...entidades.cultivos.pino import Pino
    from ...entidades.cultivos.olivo import Olivo

class ArbolService(CultivoService, ABC):
    """Servicio base abstracto para operaciones específicas de Árboles."""

    def crecer(self, arbol: 'Arbol') -> None:
        """Aplica el crecimiento en altura específico para cada tipo de árbol.

        Args:
            arbol (Arbol): La instancia del árbol que va a crecer.
        """
        # Las importaciones se hacen aquí para evitar ciclos si Arbol necesitara
        # importar algo relacionado con servicios.
        from ...entidades.cultivos.pino import Pino
        from ...entidades.cultivos.olivo import Olivo

        crecimiento = 0.0
        if isinstance(arbol, Pino):
            crecimiento = CRECIMIENTO_PINO
        elif isinstance(arbol, Olivo):
            crecimiento = CRECIMIENTO_OLIVO

        if crecimiento > 0:
            nueva_altura = arbol.get_altura() + crecimiento
            arbol.set_altura(nueva_altura)
            print(f"  -> Árbol ID {arbol.get_id()} creció {crecimiento:.2f}m. Altura actual: {nueva_altura:.2f}m.")

    def mostrar_datos(self, arbol: 'Arbol') -> None:
        """Muestra los datos comunes a todos los árboles, incluyendo la altura.

        Args:
            arbol (Arbol): La instancia del árbol a mostrar.
        """
        super().mostrar_datos(arbol)
        print(f"Altura: {arbol.get_altura():.2f} m")


# ================================================================================
# ARCHIVO 3/8: cultivo_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\cultivo_service.py
# ================================================================================

# --- Standard library imports ---
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
from ...patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy

if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo

class CultivoService(ABC):
    """Servicio base abstracto para operaciones de negocio sobre cultivos.

    Esta clase aplica el patrón Strategy al delegar el algoritmo de absorción
    de agua a un objeto de estrategia que se inyecta en el constructor.
    """

    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy):
        """Inicializa el servicio con una estrategia de absorción específica.

        Args:
            estrategia_absorcion (AbsorcionAguaStrategy): Una instancia de una
                estrategia concreta que define cómo el cultivo absorberá agua.
                Esto es un ejemplo de Inyección de Dependencias.
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(self, cultivo: 'Cultivo') -> int:
        """Calcula y aplica la absorción de agua delegando en la estrategia.

        Args:
            cultivo (Cultivo): La instancia del cultivo que va a absorber agua.

        Returns:
            int: La cantidad de agua en litros que fue absorbida.
        """
        # Simulamos datos ambientales para pasar a la estrategia
        temperatura_actual = 15.0
        humedad_actual = 40.0

        # Delegación de la lógica al objeto Strategy
        agua_absorvida = self._estrategia_absorcion.calcular_absorcion(
            date.today(), temperatura_actual, humedad_actual, cultivo
        )
        cultivo.set_agua(cultivo.get_agua() + agua_absorvida)
        print(f"  -> Cultivo ID {cultivo.get_id()} absorbió {agua_absorvida}L de agua.")
        return agua_absorvida

    @abstractmethod
    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """Muestra los datos base comunes a todos los cultivos.

        Las clases hijas deben extender este método para añadir información específica.

        Args:
            cultivo (Cultivo): La instancia del cultivo a mostrar.
        """
        print(f"Cultivo: {cultivo.__class__.__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
        print(f"ID: {cultivo.get_id()}")


# ================================================================================
# ARCHIVO 4/8: cultivo_service_registry.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\cultivo_service_registry.py
# ================================================================================

# --- Standard library imports ---
from threading import Lock
from typing import Dict, Type, Callable, TYPE_CHECKING

# --- Local application imports ---
# Se utiliza TYPE_CHECKING para permitir el tipado estático sin causar
# importaciones reales en tiempo de ejecución, evitando dependencias circulares.
if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo

class CultivoServiceRegistry:
    """Registro centralizado para servicios de cultivo.

    Implementa el patrón Singleton para garantizar una única instancia global,
    y el patrón Registry para mapear tipos de cultivo a sus servicios
    correspondientes, permitiendo un despacho polimórfico de operaciones.
    Utiliza importaciones locales en la inicialización para evitar
    dependencias circulares.
    """
    _instance = None
    _lock = Lock()  # Para garantizar la seguridad en entornos multihilo (thread-safety)

    def __new__(cls):
        """Implementación del patrón Singleton.

        Utiliza un double-checked locking para asegurar que la instancia se cree
        una sola vez de forma segura en entornos con múltiples hilos.
        """
        if cls._instance is None:
            with cls._lock:
                # Se vuelve a verificar por si otro hilo estaba esperando el lock
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._inicializar_servicios_y_handlers()
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'CultivoServiceRegistry':
        """Método de acceso estático a la instancia única del Singleton.

        Permite una inicialización perezosa (lazy initialization), ya que la
        instancia solo se crea la primera vez que se solicita.

        Returns:
            CultivoServiceRegistry: La única instancia de esta clase.
        """
        if cls._instance is None:
            cls()  # Llama a __new__ para crear la instancia si aún no existe
        return cls._instance

    def _inicializar_servicios_y_handlers(self) -> None:
        """Inicializa los servicios y mapea los handlers para el despacho.

        Este método se llama una sola vez gracias al Singleton. Las importaciones
        se realizan aquí dentro (importaciones locales) para romper los ciclos
        de dependencia que ocurrirían si estuvieran en el nivel superior del módulo.
        """
        # --- 1. Importaciones locales ---
        from ...entidades.cultivos.pino import Pino
        from ...entidades.cultivos.olivo import Olivo
        from ...entidades.cultivos.lechuga import Lechuga
        from ...entidades.cultivos.zanahoria import Zanahoria
        from .pino_service import PinoService
        from .olivo_service import OlivoService
        from .lechuga_service import LechugaService
        from .zanahoria_service import ZanahoriaService

        # --- 2. Instanciar servicios ---
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()

        # --- 3. Mapeado de handlers (Implementación del Patrón Registry) ---
        self._absorber_agua_handlers: Dict[Type['Cultivo'], Callable] = {
            Pino: self._pino_service.absorver_agua,
            Olivo: self._olivo_service.absorver_agua,
            Lechuga: self._lechuga_service.absorver_agua,
            Zanahoria: self._zanahoria_service.absorver_agua,
        }
        self._mostrar_datos_handlers: Dict[Type['Cultivo'], Callable] = {
            Pino: self._pino_service.mostrar_datos,
            Olivo: self._olivo_service.mostrar_datos,
            Lechuga: self._lechuga_service.mostrar_datos,
            Zanahoria: self._zanahoria_service.mostrar_datos,
        }
        self._crecer_handlers: Dict[Type['Cultivo'], Callable] = {
            Pino: self._pino_service.crecer,
            Olivo: self._olivo_service.crecer,
        }
        print("[Singleton] Instancia de CultivoServiceRegistry creada e inicializada.")

    # --- 4. Métodos públicos de Despacho (Dispatch) ---

    def absorber_agua(self, cultivo: 'Cultivo') -> int:
        """Busca el handler apropiado y ejecuta la absorción de agua.

        Este método realiza un despacho polimórfico basado en el tipo del objeto
        'cultivo', eliminando la necesidad de condicionales `isinstance`.

        Args:
            cultivo (Cultivo): La instancia del cultivo que absorberá agua.

        Returns:
            int: La cantidad de agua en litros que fue absorbida.

        Raises:
            ValueError: Si no se encuentra un handler registrado para el tipo de cultivo.
        """
        handler = self._absorber_agua_handlers.get(type(cultivo))
        if not handler:
            raise ValueError(f"No hay un handler de absorción para el tipo {type(cultivo).__name__}")
        return handler(cultivo)

    def crecer(self, cultivo: 'Cultivo') -> None:
        """Busca el handler de crecimiento y lo ejecuta si el cultivo es un tipo que puede crecer.

        Args:
            cultivo (Cultivo): La instancia del cultivo.
        """
        handler = self._crecer_handlers.get(type(cultivo))
        if handler:
            handler(cultivo)

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """Busca el handler apropiado y ejecuta la visualización de datos.

        Args:
            cultivo (Cultivo): La instancia del cultivo a mostrar.

        Raises:
            ValueError: Si no se encuentra un handler registrado para el tipo de cultivo.
        """
        handler = self._mostrar_datos_handlers.get(type(cultivo))
        if not handler:
            raise ValueError(f"No hay un handler para mostrar datos del tipo {type(cultivo).__name__}")
        handler(cultivo)



# ================================================================================
# ARCHIVO 5/8: lechuga_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\lechuga_service.py
# ================================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .cultivo_service import CultivoService
from ...patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from ...constantes import ABSORCION_CONSTANTE_LECHUGA

if TYPE_CHECKING:
    from ...entidades.cultivos.lechuga import Lechuga

class LechugaService(CultivoService):
    """Servicio específico para la lógica de negocio de las Lechugas."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción constante."""
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_LECHUGA))

    def mostrar_datos(self, lechuga: 'Lechuga') -> None:
        """Muestra los datos completos de una Lechuga.

        Args:
            lechuga (Lechuga): La instancia de la lechuga a mostrar.
        """
        super().mostrar_datos(lechuga)
        print(f"Variedad: {lechuga.get_variedad()}")
        print(f"Requiere Invernadero: {'Sí' if lechuga.requiere_invernadero() else 'No'}")


# ================================================================================
# ARCHIVO 6/8: olivo_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\olivo_service.py
# ================================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .arbol_service import ArbolService
from ...patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy

if TYPE_CHECKING:
    from ...entidades.cultivos.olivo import Olivo

class OlivoService(ArbolService):
    """Servicio específico para la lógica de negocio de los Olivos."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción estacional."""
        super().__init__(AbsorcionSeasonalStrategy())

    def mostrar_datos(self, olivo: 'Olivo') -> None:
        """Muestra los datos completos de un Olivo, incluyendo su tipo de aceituna.

        Args:
            olivo (Olivo): La instancia del olivo a mostrar.
        """
        super().mostrar_datos(olivo)
        print(f"Tipo de aceituna: {olivo.get_tipo_aceituna().name}")


# ================================================================================
# ARCHIVO 7/8: pino_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\pino_service.py
# ================================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .arbol_service import ArbolService
from ...patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy

if TYPE_CHECKING:
    from ...entidades.cultivos.pino import Pino

class PinoService(ArbolService):
    """Servicio específico para la lógica de negocio de los Pinos."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción estacional."""
        super().__init__(AbsorcionSeasonalStrategy())

    def mostrar_datos(self, pino: 'Pino') -> None:
        """Muestra los datos completos de un Pino, incluyendo su variedad.

        Args:
            pino (Pino): La instancia del pino a mostrar.
        """
        super().mostrar_datos(pino)
        print(f"Variedad: {pino.get_variedad()}")


# ================================================================================
# ARCHIVO 8/8: zanahoria_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\zanahoria_service.py
# ================================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from .cultivo_service import CultivoService
from ...patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from ...constantes import ABSORCION_CONSTANTE_ZANAHORIA

if TYPE_CHECKING:
    from ...entidades.cultivos.zanahoria import Zanahoria

class ZanahoriaService(CultivoService):
    """Servicio específico para la lógica de negocio de las Zanahorias."""

    def __init__(self):
        """Inicializa el servicio inyectando la estrategia de absorción constante."""
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_ZANAHORIA))

    def mostrar_datos(self, zanahoria: 'Zanahoria') -> None:
        """Muestra los datos completos de una Zanahoria.

        Args:
            zanahoria (Zanahoria): La instancia de la zanahoria a mostrar.
        """
        super().mostrar_datos(zanahoria)
        print(f"Es Baby Carrot: {'Sí' if zanahoria.es_baby_carrot() else 'No'}")


