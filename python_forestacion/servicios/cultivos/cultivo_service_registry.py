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

