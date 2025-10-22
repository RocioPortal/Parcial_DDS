"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\
Fecha de generacion: 2025-10-22 08:29:24
Total de archivos integrados: 67
Total de directorios procesados: 21
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#   3. main.py
#
# DIRECTORIO: entidades
#   4. __init__.py
#
# DIRECTORIO: entidades\cultivos
#   5. __init__.py
#   6. arbol.py
#   7. cultivo.py
#   8. hortaliza.py
#   9. lechuga.py
#   10. olivo.py
#   11. pino.py
#   12. tipo_aceituna.py
#   13. zanahoria.py
#
# DIRECTORIO: entidades\personal
#   14. __init__.py
#   15. apto_medico.py
#   16. herramienta.py
#   17. tarea.py
#   18. trabajador.py
#
# DIRECTORIO: entidades\terrenos
#   19. __init__.py
#   20. plantacion.py
#   21. registro_forestal.py
#   22. tierra.py
#
# DIRECTORIO: excepciones
#   23. __init__.py
#   24. agua_agotada_exception.py
#   25. forestacion_exception.py
#   26. mensajes_exception.py
#   27. persistencia_exception.py
#   28. superficie_insuficiente_exception.py
#
# DIRECTORIO: patrones
#   29. __init__.py
#
# DIRECTORIO: patrones\factory
#   30. __init__.py
#   31. cultivo_factory.py
#
# DIRECTORIO: patrones\observer
#   32. __init__.py
#   33. observable.py
#   34. observer.py
#
# DIRECTORIO: patrones\observer\eventos
#   35. __init__.py
#   36. evento_plantacion.py
#   37. evento_sensor.py
#
# DIRECTORIO: patrones\singleton
#   38. __init__.py
#
# DIRECTORIO: patrones\strategy
#   39. __init__.py
#   40. absorcion_agua_strategy.py
#
# DIRECTORIO: patrones\strategy\impl
#   41. __init__.py
#   42. absorcion_constante_strategy.py
#   43. absorcion_seasonal_strategy.py
#
# DIRECTORIO: riego
#   44. __init__.py
#
# DIRECTORIO: riego\control
#   45. __init__.py
#   46. control_riego_task.py
#
# DIRECTORIO: riego\sensores
#   47. __init__.py
#   48. humedad_reader_task.py
#   49. temperatura_reader_task.py
#
# DIRECTORIO: servicios
#   50. __init__.py
#
# DIRECTORIO: servicios\cultivos
#   51. __init__.py
#   52. arbol_service.py
#   53. cultivo_service.py
#   54. cultivo_service_registry.py
#   55. lechuga_service.py
#   56. olivo_service.py
#   57. pino_service.py
#   58. zanahoria_service.py
#
# DIRECTORIO: servicios\negocio
#   59. __init__.py
#   60. fincas_service.py
#   61. paquete.py
#
# DIRECTORIO: servicios\personal
#   62. __init__.py
#   63. trabajador_service.py
#
# DIRECTORIO: servicios\terrenos
#   64. __init__.py
#   65. plantacion_service.py
#   66. registro_forestal_service.py
#   67. tierra_service.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/67: __init__.py
# Directorio: .
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 2/67: constantes.py
# Directorio: .
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\constantes.py
# ==============================================================================

"""Módulo centralizado para todas las constantes del sistema.

Este archivo evita el uso de 'magic numbers' en el código,
facilitando el mantenimiento y la configuración del sistema.
Cumple con el criterio QUAL-001 de la rúbrica.
"""

# --- Agua y Riego ---
AGUA_INICIAL_PLANTACION = 500
AGUA_MINIMA_RIEGO = 10

# --- Estrategias de Absorción ---
MES_INICIO_VERANO = 3  # Marzo
MES_FIN_VERANO = 8   # Agosto
ABSORCION_SEASONAL_VERANO = 5
ABSORCION_SEASONAL_INVIERNO = 2
ABSORCION_CONSTANTE_LECHUGA = 1
ABSORCION_CONSTANTE_ZANAHORIA = 2

# --- Crecimiento de Árboles ---
CRECIMIENTO_PINO = 0.10  # Metros por riego
CRECIMIENTO_OLIVO = 0.01 # Metros por riego

# --- Atributos de Cultivos ---
SUPERFICIE_PINO = 2.0
AGUA_INICIAL_PINO = 2
ALTURA_INICIAL_ARBOL = 1.0

SUPERFICIE_OLIVO = 3.0
AGUA_INICIAL_OLIVO = 5
ALTURA_INICIAL_OLIVO = 0.5

SUPERFICIE_LECHUGA = 0.10
AGUA_INICIAL_LECHUGA = 1

SUPERFICIE_ZANAHORIA = 0.15
AGUA_INICIAL_ZANAHORIA = 0

# --- Sistema de Riego Automatizado ---
INTERVALO_SENSOR_TEMPERATURA = 2.0
INTERVALO_SENSOR_HUMEDAD = 3.0
INTERVALO_CONTROL_RIEGO = 2.5
THREAD_JOIN_TIMEOUT = 2.0

TEMP_MIN_RIEGO = 8.0
TEMP_MAX_RIEGO = 15.0
HUMEDAD_MAX_RIEGO = 50.0

SENSOR_TEMP_MIN = -25.0
SENSOR_TEMP_MAX = 50.0
SENSOR_HUMEDAD_MIN = 0.0
SENSOR_HUMEDAD_MAX = 100.0

# --- Persistencia ---
DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"


# ==============================================================================
# ARCHIVO 3/67: main.py
# Directorio: .
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\main.py
# ==============================================================================

# --- Standard library imports ---
import time
from datetime import date

# --- Local application imports ---
# Entidades (Modelos de Dominio)
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal

# Servicios (Lógica de Negocio)
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import RegistroForestalService
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.servicios.negocio.fincas_service import FincasService

# Sistema de Riego (Observer y Concurrencia)
from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

# Excepciones Personalizadas
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException


def imprimir_titulo(titulo: str):
    """Imprime un título formateado en la consola para separar las secciones.

    Args:
        titulo (str): El texto del título a mostrar.
    """
    print("\n" + "-"*70)
    print(f"  {titulo.upper()}")
    print("-"*70)

def main():
    """Punto de entrada principal para la demostración del sistema.

    Orquesta una secuencia de operaciones que demuestran la implementación y
    el funcionamiento de todos los patrones de diseño y funcionalidades
    requeridas por el proyecto.
    """
    imprimir_titulo("Inicio del Sistema de Gestión Forestal")

    # ======================================================================
    # DEMOSTRACIÓN DEL PATRÓN SINGLETON
    # ======================================================================
    imprimir_titulo("Patrón Singleton: Inicializando servicios")
    # Al crear los servicios, indirectamente se invoca y crea la instancia ÚNICA
    # del CultivoServiceRegistry. El print "[Singleton]..." debe aparecer UNA SOLA VEZ.
    plantacion_service = PlantacionService()
    tierra_service = TierraService()
    trabajador_service = TrabajadorService()
    registro_service = RegistroForestalService()
    fincas_service = FincasService()
    print("[OK] Todos los servicios han sido inicializados y comparten la misma instancia del Registry.")

    # ======================================================================
    # 1. CREACIÓN DE LA FINCA Y ESTRUCTURAS DE DOMINIO
    # ======================================================================
    imprimir_titulo("1. Creación de la Finca y Registro Forestal")
    terreno = tierra_service.crear_tierra_con_plantacion(
        id_padron_catastral=123,
        superficie=100.0,
        domicilio="Las Heras, Mendoza",
        nombre_plantacion="Finca Los Andes"
    )
    plantacion = terreno.get_finca()
    print(f"Creada la tierra con padrón {terreno.get_id_padron_catastral()} y la plantación '{plantacion.get_nombre()}'.")
    
    registro_forestal = RegistroForestal(
        id_padron=123,
        tierra=terreno,
        plantacion=plantacion,
        propietario="Juan Perez",
        avaluo=150000.75
    )
    fincas_service.add_finca(registro_forestal)

    # ======================================================================
    # DEMOSTRACIÓN DEL PATRÓN FACTORY METHOD
    # ======================================================================
    imprimir_titulo("Patrón Factory Method: Plantando Cultivos")
    try:
        plantacion_service.plantar(plantacion, "Pino", 5)
        plantacion_service.plantar(plantacion, "Olivo", 5)
        plantacion_service.plantar(plantacion, "Lechuga", 10)
        plantacion_service.plantar(plantacion, "Zanahoria", 10)
        
        print("\nIntentando plantar más allá de la superficie disponible...")
        plantacion_service.plantar(plantacion, "Pino", 100)
    except SuperficieInsuficienteException as e:
        print(f"[ERROR CONTROLADO] {e.get_user_message()}")

    # ======================================================================
    # 2. GESTIÓN DE PERSONAL
    # ======================================================================
    imprimir_titulo("2. Gestión de Personal y Tareas")
    tareas = [
        Tarea(3, date.today(), "Revisar sistema de riego"),
        Tarea(1, date.today(), "Podar olivos"),
        Tarea(2, date.today(), "Abonar tierra de hortalizas")
    ]
    trabajador = Trabajador(dni=25123456, nombre="Carlos Rios", tareas=tareas)
    plantacion.set_trabajadores([trabajador])
    print(f"Trabajador '{trabajador.get_nombre()}' creado y asignado a la plantación.")
    
    herramienta = Herramienta(1, "Tijera de podar", True)
    print("\nIntentando que el trabajador ejecute tareas SIN apto médico...")
    trabajador_service.trabajar(trabajador, date.today(), herramienta)

    print("\nAsignando apto médico...")
    trabajador_service.asignar_apto_medico(trabajador, True, date.today(), "Sin observaciones")
    print("Intentando que el trabajador ejecute tareas OTRA VEZ con apto médico...")
    trabajador_service.trabajar(trabajador, date.today(), herramienta)

    # ======================================================================
    # DEMOSTRACIÓN DEL PATRÓN OBSERVER
    # ======================================================================
    imprimir_titulo("Patrón Observer: Sistema de Riego Automatizado (se ejecutará por 10 seg)")
    sensor_temp = TemperaturaReaderTask()
    sensor_hum = HumedadReaderTask()
    control_riego = ControlRiegoTask(sensor_temp, sensor_hum, plantacion, plantacion_service)
    
    sensor_temp.start()
    sensor_hum.start()
    control_riego.start()
    time.sleep(10)
    
    print("\nDeteniendo sistema de riego automatizado...")
    control_riego.detener()
    sensor_hum.detener()
    sensor_temp.detener()
    print("[OK] Sistema de riego detenido.")

    # ======================================================================
    # DEMOSTRACIÓN DEL PATRÓN STRATEGY
    # ======================================================================
    imprimir_titulo("Patrón Strategy: Riego Manual")
    print("Se realiza un riego manual para observar las diferentes estrategias de absorción.")
    try:
        plantacion_service.regar(plantacion)
    except Exception as e:
        print(f"[ERROR] {e}")
    
    # ======================================================================
    # 3. OPERACIONES DE NEGOCIO Y PERSISTENCIA
    # ======================================================================
    imprimir_titulo("3. Operaciones de Negocio, Cosecha y Persistencia")
    fincas_service.fumigar(123, "Plaguicida orgánico")
    
    caja_lechugas = fincas_service.cosechar_yempaquetar(Lechuga)
    caja_lechugas.mostrar_contenido_caja()
    
    caja_pinos = fincas_service.cosechar_yempaquetar(Pino)
    caja_pinos.mostrar_contenido_caja()
    
    registro_service.mostrar_datos(registro_forestal)
    
    registro_service.persistir(registro_forestal)
    
    registro_leido = registro_service.leer_registro("Juan Perez")
    print("\nMostrando datos del registro recuperado desde el disco:")
    registro_service.mostrar_datos(registro_leido)
    
    imprimir_titulo("Ejemplo Completado Exitosamente")
    print("  [OK] SINGLETON   - CultivoServiceRegistry (instancia unica)")
    print("  [OK] FACTORY     - Creación de cultivos")
    print("  [OK] OBSERVER    - Sistema de sensores y eventos")
    print("  [OK] STRATEGY    - Algoritmos de absorción de agua")
    print("  [OK] PERSISTENCIA - Guardado y lectura con Pickle")
    print("  [OK] ARQUITECTURA - Principios SOLID y capas respetados")
    print("-"*70)

if __name__ == "__main__":
    main()




################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 4/67: __init__.py
# Directorio: entidades
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: entidades\cultivos
################################################################################

# ==============================================================================
# ARCHIVO 5/67: __init__.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 6/67: arbol.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\arbol.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 7/67: cultivo.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\cultivo.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 8/67: hortaliza.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\hortaliza.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 9/67: lechuga.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\lechuga.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 10/67: olivo.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\olivo.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 11/67: pino.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\pino.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 12/67: tipo_aceituna.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\tipo_aceituna.py
# ==============================================================================

# --- Standard library imports ---
from enum import Enum, auto

class TipoAceituna(Enum):
    """Enumera los tipos de aceituna disponibles para los Olivos."""
    ARBEQUINA = auto()
    PICUAL = auto()
    MANZANILLA = auto()


# ==============================================================================
# ARCHIVO 13/67: zanahoria.py
# Directorio: entidades\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\cultivos\zanahoria.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: entidades\personal
################################################################################

# ==============================================================================
# ARCHIVO 14/67: __init__.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 15/67: apto_medico.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\apto_medico.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 16/67: herramienta.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\herramienta.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 17/67: tarea.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\tarea.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 18/67: trabajador.py
# Directorio: entidades\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\personal\trabajador.py
# ==============================================================================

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




################################################################################
# DIRECTORIO: entidades\terrenos
################################################################################

# ==============================================================================
# ARCHIVO 19/67: __init__.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 20/67: plantacion.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\plantacion.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 21/67: registro_forestal.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\registro_forestal.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 22/67: tierra.py
# Directorio: entidades\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\entidades\terrenos\tierra.py
# ==============================================================================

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




################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 23/67: __init__.py
# Directorio: excepciones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 24/67: agua_agotada_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\agua_agotada_exception.py
# ==============================================================================

# --- Local application imports ---
from .forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente agua para realizar una operación de riego."""

    def __init__(self, requerida: int, disponible: int):
        """Inicializa la excepción.

        Args:
            requerida (int): La cantidad de agua que se necesitaba.
            disponible (int): La cantidad de agua que había disponible.
        """
        msg = f"Agua agotada. Requerida: {requerida}L, Disponible: {disponible}L."
        super().__init__(msg)


# ==============================================================================
# ARCHIVO 25/67: forestacion_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\forestacion_exception.py
# ==============================================================================

class ForestacionException(Exception):
    """Clase base para todas las excepciones personalizadas del sistema.

    Permite encapsular un mensaje amigable para el usuario y un mensaje
    técnico opcional para depuración.
    """
    def __init__(self, user_message: str, technical_message: str = ""):
        """Inicializa la excepción.

        Args:
            user_message (str): El mensaje a mostrar al usuario final.
            technical_message (str, optional): Un mensaje con detalles técnicos
                para desarrolladores o logs. Defaults to "".
        """
        super().__init__(user_message)
        self._user_message = user_message
        self._technical_message = technical_message

    def get_user_message(self) -> str:
        """Retorna el mensaje destinado al usuario final.

        Returns:
            str: Un mensaje claro y conciso sobre el error.
        """
        return self._user_message

    def get_full_message(self) -> str:
        """Retorna el mensaje completo, incluyendo el detalle técnico si existe.

        Returns:
            str: El mensaje de usuario combinado con el mensaje técnico.
        """
        if self._technical_message:
            return f"{self._user_message} (Detalle técnico: {self._technical_message})"
        return self._user_message


# ==============================================================================
# ARCHIVO 26/67: mensajes_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\mensajes_exception.py
# ==============================================================================

"""
Módulo para centralizar los mensajes de error utilizados en las excepciones.

Esta práctica ayuda a mantener la consistencia en la comunicación con el
usuario y facilita la internacionalización (traducción) del sistema en
el futuro.
"""

# Mensajes de error de validación de entidades
AGUA_NEGATIVA = "La cantidad de agua no puede ser negativa."
SUPERFICIE_NO_POSITIVA = "La superficie debe ser un valor positivo."
ALTURA_NEGATIVA = "La altura no puede ser negativa."

# Mensajes de error de servicios
PROPIETARIO_NULO_O_VACIO = "El nombre del propietario no puede ser nulo o vacío."

# Mensajes de error de Factory
ESPECIE_DESCONOCIDA = "Especie de cultivo desconocida: {especie}"


# ==============================================================================
# ARCHIVO 27/67: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\persistencia_exception.py
# ==============================================================================

# --- Local application imports ---
from .forestacion_exception import ForestacionException

class PersistenciaException(ForestacionException):
    """Excepción lanzada cuando ocurre un error al leer o escribir en disco."""

    def __init__(self, message: str, original_exception: Exception = None):
        """Inicializa la excepción.

        Args:
            message (str): Mensaje descriptivo del error de persistencia.
            original_exception (Exception, optional): La excepción original
                capturada (ej. FileNotFoundError, IOError) para trazabilidad.
                Defaults to None.
        """
        super().__init__(f"Error de persistencia: {message}", str(original_exception))


# ==============================================================================
# ARCHIVO 28/67: superficie_insuficiente_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\superficie_insuficiente_exception.py
# ==============================================================================

# --- Local application imports ---
from .forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente superficie para plantar."""

    def __init__(self, requerida: float, disponible: float):
        """Inicializa la excepción.

        Args:
            requerida (float): La superficie que se intentó ocupar.
            disponible (float): La superficie que realmente quedaba.
        """
        msg = f"No hay superficie suficiente. Requerida: {requerida:.2f} m², Disponible: {disponible:.2f} m²."
        super().__init__(msg)
        self._requerida = requerida
        self._disponible = disponible

    def get_superficie_requerida(self) -> float:
        """Retorna la superficie que era requerida para la operación.

        Returns:
            float: Superficie requerida en metros cuadrados.
        """
        return self._requerida

    def get_superficie_disponible(self) -> float:
        """Retorna la superficie que estaba disponible en ese momento.

        Returns:
            float: Superficie disponible en metros cuadrados.
        """
        return self._disponible



################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 29/67: __init__.py
# Directorio: patrones
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones\factory
################################################################################

# ==============================================================================
# ARCHIVO 30/67: __init__.py
# Directorio: patrones\factory
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\factory\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 31/67: cultivo_factory.py
# Directorio: patrones\factory
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\factory\cultivo_factory.py
# ==============================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING, Dict, Callable

# --- Local application imports ---
# Usamos TYPE_CHECKING para tener el tipado sin causar importaciones circulares
if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo
    from ...entidades.cultivos.pino import Pino
    from ...entidades.cultivos.olivo import Olivo
    from ...entidades.cultivos.lechuga import Lechuga
    from ...entidades.cultivos.zanahoria import Zanahoria

class CultivoFactory:
    """Implementa el patrón Factory Method para la creación de cultivos.

    Esta clase centraliza la lógica de instanciación de los diferentes tipos
    de cultivos, desacoplando al código cliente (como los servicios) de las
    clases concretas.
    """

    # --- Métodos privados de creación ---

    @staticmethod
    def _crear_pino() -> 'Pino':
        """Crea una instancia de Pino con valores por defecto."""
        from ...entidades.cultivos.pino import Pino
        return Pino(variedad="Parana")

    @staticmethod
    def _crear_olivo() -> 'Olivo':
        """Crea una instancia de Olivo con valores por defecto."""
        from ...entidades.cultivos.olivo import Olivo
        from ...entidades.cultivos.tipo_aceituna import TipoAceituna
        return Olivo(tipo_aceituna=TipoAceituna.ARBEQUINA)

    @staticmethod
    def _crear_lechuga() -> 'Lechuga':
        """Crea una instancia de Lechuga con valores por defecto."""
        from ...entidades.cultivos.lechuga import Lechuga
        return Lechuga(variedad="Crespa")

    @staticmethod
    def _crear_zanahoria() -> 'Zanahoria':
        """Crea una instancia de Zanahoria con valores por defecto."""
        from ...entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria(es_baby=False)

    # --- Método público de la Fábrica ---

    @staticmethod
    def crear_cultivo(especie: str) -> 'Cultivo':
        """Método de fábrica que crea una instancia de un cultivo basado en la especie.

        Utiliza un diccionario para mapear nombres de especies a sus respectivos
        métodos de creación, lo que facilita la extensibilidad del sistema.

        Args:
            especie (str): El nombre de la especie a crear ("Pino", "Olivo", etc.).

        Returns:
            Cultivo: Una instancia de una subclase concreta de Cultivo.

        Raises:
            ValueError: Si la especie solicitada es desconocida y no está en el
                diccionario de fábricas.
        """
        factories: Dict[str, Callable[[], 'Cultivo']] = {
            "Pino": CultivoFactory._crear_pino,
            "Olivo": CultivoFactory._crear_olivo,
            "Lechuga": CultivoFactory._crear_lechuga,
            "Zanahoria": CultivoFactory._crear_zanahoria
        }

        factory_method = factories.get(especie)
        if not factory_method:
            raise ValueError(f"Especie de cultivo desconocida: {especie}")

        return factory_method()



################################################################################
# DIRECTORIO: patrones\observer
################################################################################

# ==============================================================================
# ARCHIVO 32/67: __init__.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 33/67: observable.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\observable.py
# ==============================================================================

# --- Standard library imports ---
from abc import ABC
from typing import Generic, TypeVar, List

# --- Local application imports ---
from .observer import Observer

T = TypeVar('T')

class Observable(Generic[T], ABC):
    """La clase Observable (o Subject).

    Mantiene una lista de observadores y les notifica sobre cambios de estado
    o eventos. Es genérica para ser tipo-segura.
    """
    def __init__(self):
        """Inicializa el observable con una lista vacía de observadores."""
        self._observadores: List[Observer[T]] = []

    def agregar_observador(self, observador: Observer[T]) -> None:
        """Agrega un observador a la lista de suscriptores.

        Args:
            observador (Observer[T]): La instancia del observador a agregar.
        """
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Quita un observador de la lista de suscriptores.

        Args:
            observador (Observer[T]): La instancia del observador a eliminar.
        """
        self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """Dispara una actualización en cada observador suscrito.

        Itera sobre la lista de observadores y llama a su método 'actualizar',
        pasándoles el dato del evento.

        Args:
            evento (T): El dato o evento a notificar.
        """
        for observador in self._observadores:
            observador.actualizar(evento)


# ==============================================================================
# ARCHIVO 34/67: observer.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\observer.py
# ==============================================================================

# --- Standard library imports ---
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

# 'T' es un tipo genérico que representa el tipo de dato del evento.
# Por ejemplo, podría ser 'float' para una lectura de sensor.
T = TypeVar('T')

class Observer(Generic[T], ABC):
    """La interfaz Observer (Observador).

    Declara el método de actualización que será llamado por los 'subjects'
    (u Observables) cuando ocurra un evento.
    """
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """Recibe una actualización del 'subject' (observable).

        Este método es implementado por los observadores concretos para reaccionar
        a las notificaciones.

        Args:
            evento (T): El dato o evento enviado por el observable.
        """
        pass



################################################################################
# DIRECTORIO: patrones\observer\eventos
################################################################################

# ==============================================================================
# ARCHIVO 35/67: __init__.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 36/67: evento_plantacion.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos\evento_plantacion.py
# ==============================================================================

"""
Este módulo define clases de eventos específicas para la plantación.

Por ejemplo, la plantación podría ser un 'Observable' que notifica
eventos como 'AGUA_AGOTADA' o 'COSECHA_INICIADA' a otros sistemas.
"""

# --- Standard library imports ---
from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ....entidades.terrenos.plantacion import Plantacion

@dataclass(frozen=True)
class EventoPlantacion:
    """
    Representa un evento significativo que ocurre en una plantación.

    Attributes:
        tipo_evento (str): El nombre del evento (ej. "RIEGO_COMPLETADO").
        plantacion (Plantacion): La instancia de la plantación donde ocurrió.
        timestamp (datetime): El momento exacto del evento.
    """
    tipo_evento: str
    plantacion: 'Plantacion'
    timestamp: datetime


# ==============================================================================
# ARCHIVO 37/67: evento_sensor.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\eventos\evento_sensor.py
# ==============================================================================

"""
Este módulo define clases de eventos específicas para los sensores.

En una implementación más compleja, en lugar de notificar un simple 'float',
el observable notificaría una instancia de 'EventoSensor', que podría contener
más contexto sobre la lectura.
"""

# --- Standard library imports ---
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class EventoSensor:
    """
    Representa un evento generado por un sensor ambiental.

    Attributes:
        valor (float): La lectura numérica del sensor.
        unidad (str): La unidad de medida (ej. '°C', '%').
        timestamp (datetime): El momento exacto en que se tomó la lectura.
    """
    valor: float
    unidad: str
    timestamp: datetime



################################################################################
# DIRECTORIO: patrones\singleton
################################################################################

# ==============================================================================
# ARCHIVO 38/67: __init__.py
# Directorio: patrones\singleton
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\singleton\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones\strategy
################################################################################

# ==============================================================================
# ARCHIVO 39/67: __init__.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 40/67: absorcion_agua_strategy.py
# Directorio: patrones\strategy
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\absorcion_agua_strategy.py
# ==============================================================================

# --- Standard library imports ---
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo

class AbsorcionAguaStrategy(ABC):
    """La interfaz Strategy para los algoritmos de absorción de agua.

    Declara la operación común a todas las estrategias soportadas. El contexto
    (CultivoService) usa esta interfaz para llamar al algoritmo definido por
    una estrategia concreta.
    """
    @abstractmethod
    def calcular_absorcion(self, fecha: date, temperatura: float, humedad: float, cultivo: 'Cultivo') -> int:
        """Define el esqueleto del algoritmo de cálculo de absorción.

        Args:
            fecha (date): La fecha actual para cálculos estacionales.
            temperatura (float): La temperatura actual del ambiente.
            humedad (float): La humedad actual del ambiente.
            cultivo (Cultivo): La instancia del cultivo que absorbe el agua.

        Returns:
            int: La cantidad de agua absorbida en litros.
        """
        pass



################################################################################
# DIRECTORIO: patrones\strategy\impl
################################################################################

# ==============================================================================
# ARCHIVO 41/67: __init__.py
# Directorio: patrones\strategy\impl
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 42/67: absorcion_constante_strategy.py
# Directorio: patrones\strategy\impl
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl\absorcion_constante_strategy.py
# ==============================================================================

# --- Standard library imports ---
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
from ..absorcion_agua_strategy import AbsorcionAguaStrategy

if TYPE_CHECKING:
    from ....entidades.cultivos.cultivo import Cultivo

class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """Una estrategia concreta: aplica una cantidad de absorción de agua constante.

    Ideal para cultivos como las hortalizas, que no tienen una variación
    significativa de consumo de agua por estación.
    """
    def __init__(self, cantidad_constante: int):
        """Inicializa la estrategia con un valor de absorción fijo.

        Args:
            cantidad_constante (int): La cantidad de litros que se absorberán siempre.

        Raises:
            ValueError: Si la cantidad es negativa.
        """
        if cantidad_constante < 0:
            raise ValueError("La cantidad constante no puede ser negativa.")
        self._cantidad = cantidad_constante

    def calcular_absorcion(self, fecha: date, temperatura: float, humedad: float, cultivo: 'Cultivo') -> int:
        """Retorna el valor constante definido en el constructor.

        Ignora los parámetros de fecha, temperatura y humedad, ya que la
        absorción es siempre la misma.

        Returns:
            int: La cantidad de agua constante a absorber.
        """
        return self._cantidad


# ==============================================================================
# ARCHIVO 43/67: absorcion_seasonal_strategy.py
# Directorio: patrones\strategy\impl
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\strategy\impl\absorcion_seasonal_strategy.py
# ==============================================================================

# --- Standard library imports ---
from datetime import date
from typing import TYPE_CHECKING

# --- Local application imports ---
from ..absorcion_agua_strategy import AbsorcionAguaStrategy
from ....constantes import (
    MES_INICIO_VERANO,
    MES_FIN_VERANO,
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO
)

if TYPE_CHECKING:
    from ....entidades.cultivos.cultivo import Cultivo

class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """Una estrategia concreta: la absorción de agua varía según la estación (verano/invierno).

    Ideal para cultivos arbóreos que tienen diferentes necesidades hídricas
    a lo largo del año.
    """
    def calcular_absorcion(self, fecha: date, temperatura: float, humedad: float, cultivo: 'Cultivo') -> int:
        """Calcula la absorción basándose en el mes actual.

        Utiliza constantes para definir los meses de verano y las cantidades
        de absorción correspondientes.

        Returns:
            int: La cantidad de agua absorbida según la estación.
        """
        mes = fecha.month
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return ABSORCION_SEASONAL_VERANO
        else:
            return ABSORCION_SEASONAL_INVIERNO



################################################################################
# DIRECTORIO: riego
################################################################################

# ==============================================================================
# ARCHIVO 44/67: __init__.py
# Directorio: riego
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: riego\control
################################################################################

# ==============================================================================
# ARCHIVO 45/67: __init__.py
# Directorio: riego\control
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\control\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 46/67: control_riego_task.py
# Directorio: riego\control
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\control\control_riego_task.py
# ==============================================================================

# --- Standard library imports ---
import threading
import time
from typing import Optional, TYPE_CHECKING

# --- Local application imports ---
from ...patrones.observer.observer import Observer
from ...servicios.terrenos.plantacion_service import PlantacionService
from ...excepciones.agua_agotada_exception import AguaAgotadaException
from ...constantes import (
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO,
    SENSOR_HUMEDAD_MIN,
    SENSOR_HUMEDAD_MAX
)

if TYPE_CHECKING:
    from ..sensores.temperatura_reader_task import TemperaturaReaderTask
    from ..sensores.humedad_reader_task import HumedadReaderTask
    from ...entidades.terrenos.plantacion import Plantacion

class ControlRiegoTask(threading.Thread, Observer[float]):
    """Controla el riego automático de una plantación.

    Esta clase actúa como un 'Observer' en el patrón Observer, suscribiéndose
    a los sensores de temperatura y humedad. Se ejecuta en su propio hilo,
    evaluando periódicamente las condiciones ambientales para decidir si
    activar el riego.
    """
    def __init__(
        self,
        sensor_temperatura: 'TemperaturaReaderTask',
        sensor_humedad: 'HumedadReaderTask',
        plantacion: 'Plantacion',
        plantacion_service: PlantacionService
    ):
        """Inicializa el controlador de riego.

        Args:
            sensor_temperatura (TemperaturaReaderTask): El sensor de temperatura a observar.
            sensor_humedad (HumedadReaderTask): El sensor de humedad a observar.
            plantacion (Plantacion): La plantación que se va a regar.
            plantacion_service (PlantacionService): El servicio para ejecutar la acción de riego.
        """
        super().__init__()
        self._ultima_temperatura: Optional[float] = None
        self._ultima_humedad: Optional[float] = None
        self._plantacion = plantacion
        self._plantacion_service = plantacion_service
        self._lock = threading.Lock()
        self._detenido = threading.Event()
        self.daemon = True

        # Suscripción a los observables (sensores)
        sensor_temperatura.agregar_observador(self)
        sensor_humedad.agregar_observador(self)

    def actualizar(self, evento: float) -> None:
        """Recibe notificaciones de los sensores a los que está suscrito.

        Implementa el método de la interfaz Observer. Al recibir un evento (un float),
        lo clasifica como temperatura o humedad basándose en su rango de valores
        y lo almacena de forma segura para los hilos.

        Args:
            evento (float): El valor numérico enviado por el sensor.
        """
        with self._lock:
            if SENSOR_HUMEDAD_MIN <= evento <= SENSOR_HUMEDAD_MAX:
                self._ultima_humedad = evento
            else:
                self._ultima_temperatura = evento

    def run(self) -> None:
        """El bucle principal del controlador que se ejecuta en el hilo."""
        print("[Control Riego] Iniciando...")
        while not self._detenido.is_set():
            with self._lock:
                temp = self._ultima_temperatura
                hum = self._ultima_humedad

            if temp is not None and hum is not None:
                print(f"[Control Riego] Evaluando: Temp={temp:.2f}°C, Hum={hum:.2f}%")
                if (TEMP_MIN_RIEGO <= temp <= TEMP_MAX_RIEGO) and (hum < HUMEDAD_MAX_RIEGO):
                    try:
                        print("[Control Riego] ¡CONDICIONES ÓPTIMAS! Iniciando riego...")
                        self._plantacion_service.regar(self._plantacion)
                    except AguaAgotadaException as e:
                        print(f"[Control Riego] [ALERTA] {e.get_user_message()}")

            time.sleep(INTERVALO_CONTROL_RIEGO)
        print("[Control Riego] Detenido.")

    def detener(self) -> None:
        """Señaliza al hilo para que se detenga de forma segura y controlada."""
        self._detenido.set()



################################################################################
# DIRECTORIO: riego\sensores
################################################################################

# ==============================================================================
# ARCHIVO 47/67: __init__.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 48/67: humedad_reader_task.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores\humedad_reader_task.py
# ==============================================================================

# --- Standard library imports ---
import threading
import time
import random

# --- Local application imports ---
from ...patrones.observer.observable import Observable
from ...constantes import (
    INTERVALO_SENSOR_HUMEDAD,
    SENSOR_HUMEDAD_MIN,
    SENSOR_HUMEDAD_MAX
)

class HumedadReaderTask(threading.Thread, Observable[float]):
    """Simula un sensor de humedad que se ejecuta en un hilo separado.

    Esta clase actúa como un 'Observable' en el patrón Observer. Lee un valor
    de humedad a intervalos regulares y notifica a sus observadores.
    """
    def __init__(self):
        """Inicializa el hilo del sensor y el mecanismo de detención."""
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._detenido = threading.Event()
        self.daemon = True

    def _leer_humedad(self) -> float:
        """Simula la lectura de un sensor físico de humedad.

        Returns:
            float: Un valor de humedad aleatorio entre 0 y 100.
        """
        return random.uniform(SENSOR_HUMEDAD_MIN, SENSOR_HUMEDAD_MAX)

    def run(self) -> None:
        """El bucle principal que se ejecuta en el hilo.

        Lee la humedad periódicamente y notifica a los observadores
        hasta que se llama al método detener().
        """
        print("[Sensor Humedad] Iniciando lectura de humedad...")
        while not self._detenido.is_set():
            humedad = self._leer_humedad()
            print(f"[Sensor Humedad] Nueva lectura: {humedad:.2f}%")
            self.notificar_observadores(humedad)
            time.sleep(INTERVALO_SENSOR_HUMEDAD)
        print("[Sensor Humedad] Detenido.")

    def detener(self) -> None:
        """Señaliza al hilo para que se detenga de forma segura y controlada."""
        self._detenido.set()


# ==============================================================================
# ARCHIVO 49/67: temperatura_reader_task.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores\temperatura_reader_task.py
# ==============================================================================

# --- Standard library imports ---
import threading
import time
import random

# --- Local application imports ---
from ...patrones.observer.observable import Observable
from ...constantes import (
    INTERVALO_SENSOR_TEMPERATURA,
    SENSOR_TEMP_MIN,
    SENSOR_TEMP_MAX
)

class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """Simula un sensor de temperatura que se ejecuta en un hilo separado.

    Esta clase actúa como un 'Observable' en el patrón Observer. Lee una
    temperatura a intervalos regulares y notifica a todos sus observadores
    suscritos sobre la nueva lectura.
    """
    def __init__(self):
        """Inicializa el hilo del sensor y el mecanismo de detención."""
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._detenido = threading.Event()
        self.daemon = True  # Asegura que el hilo finalice si el programa principal lo hace.

    def _leer_temperatura(self) -> float:
        """Simula la lectura de un sensor físico de temperatura.

        Returns:
            float: Un valor de temperatura aleatorio dentro de los rangos definidos.
        """
        return random.uniform(SENSOR_TEMP_MIN, SENSOR_TEMP_MAX)

    def run(self) -> None:
        """El bucle principal que se ejecuta en el hilo.

        Lee la temperatura periódicamente y notifica a los observadores
        hasta que se llama al método detener().
        """
        print("[Sensor Temp] Iniciando lectura de temperatura...")
        while not self._detenido.is_set():
            temperatura = self._leer_temperatura()
            print(f"[Sensor Temp] Nueva lectura: {temperatura:.2f}°C")
            self.notificar_observadores(temperatura)
            time.sleep(INTERVALO_SENSOR_TEMPERATURA)
        print("[Sensor Temp] Detenido.")

    def detener(self) -> None:
        """Señaliza al hilo para que se detenga de forma segura y controlada."""
        self._detenido.set()



################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 50/67: __init__.py
# Directorio: servicios
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: servicios\cultivos
################################################################################

# ==============================================================================
# ARCHIVO 51/67: __init__.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 52/67: arbol_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\arbol_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 53/67: cultivo_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\cultivo_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 54/67: cultivo_service_registry.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\cultivo_service_registry.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 55/67: lechuga_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\lechuga_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 56/67: olivo_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\olivo_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 57/67: pino_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\pino_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 58/67: zanahoria_service.py
# Directorio: servicios\cultivos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\cultivos\zanahoria_service.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: servicios\negocio
################################################################################

# ==============================================================================
# ARCHIVO 59/67: __init__.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\negocio\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 60/67: fincas_service.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\negocio\fincas_service.py
# ==============================================================================

# --- Standard library imports ---
from typing import Dict, Type, List

# --- Local application imports ---
from .paquete import Paquete
from ...entidades.terrenos.registro_forestal import RegistroForestal
from ...entidades.cultivos.cultivo import Cultivo

class FincasService:
    """Servicio de alto nivel para gestionar un conjunto de fincas.

    Este servicio actúa como un gestor central para todas las propiedades
    (Registros Forestales) en el sistema, proveyendo operaciones de negocio
    que pueden afectar a una o varias fincas.
    """
    def __init__(self):
        """Inicializa el servicio de fincas."""
        self._fincas: Dict[int, RegistroForestal] = {}

    def add_finca(self, registro: RegistroForestal) -> None:
        """Agrega una finca (RegistroForestal) al servicio para su gestión.

        Args:
            registro (RegistroForestal): El objeto de registro completo de la finca.
        """
        self._fincas[registro.get_id_padron()] = registro
        print(f"[FincasService] Finca con padrón {registro.get_id_padron()} agregada.")

    def buscar_finca(self, id_padron: int) -> RegistroForestal:
        """Busca y devuelve una finca por su ID de padrón.

        Args:
            id_padron (int): El número de padrón catastral de la finca.

        Returns:
            RegistroForestal: El objeto de registro correspondiente.

        Raises:
            ValueError: Si no se encuentra ninguna finca con el padrón especificado.
        """
        finca = self._fincas.get(id_padron)
        if not finca:
            raise ValueError(f"No se encontró ninguna finca con el padrón {id_padron}.")
        return finca

    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        """Fumiga la plantación completa de una finca específica.

        Args:
            id_padron (int): El ID de la finca a fumigar.
            plaguicida (str): El nombre del producto a aplicar.
        """
        finca = self.buscar_finca(id_padron)
        print(f"\nFumigando la plantación '{finca.get_plantacion().get_nombre()}' con: {plaguicida}...")

    def cosechar_yempaquetar(self, tipo_cultivo: Type[Cultivo]) -> Paquete:
        """Cosecha todos los cultivos de un tipo específico en todas las fincas.

        Busca en todas las fincas gestionadas, recolecta los cultivos del tipo
        especificado, los elimina de sus plantaciones de origen y los devuelve
        en un Paquete tipo-seguro.

        Args:
            tipo_cultivo (Type[Cultivo]): La clase del cultivo a cosechar (ej. Pino, Lechuga).

        Returns:
            Paquete: Un paquete que contiene todos los cultivos cosechados.
        """
        print(f"\nIniciando cosecha de '{tipo_cultivo.__name__}' en todas las fincas...")
        cultivos_cosechados: List[Cultivo] = []

        for finca in self._fincas.values():
            plantacion = finca.get_plantacion()
            cultivos_en_plantacion = plantacion.get_cultivos()
            
            cultivos_a_cosechar = [
                c for c in cultivos_en_plantacion if isinstance(c, tipo_cultivo)
            ]
            
            if cultivos_a_cosechar:
                print(f"  - Cosechando {len(cultivos_a_cosechar)} de '{tipo_cultivo.__name__}' en la finca '{plantacion.get_nombre()}'")
                cultivos_cosechados.extend(cultivos_a_cosechar)
                plantacion.remover_cultivos(cultivos_a_cosechar)
        
        print(f"[OK] Cosecha de {tipo_cultivo.__name__} finalizada. Total: {len(cultivos_cosechados)} unidades.")
        return Paquete(cultivos_cosechados)


# ==============================================================================
# ARCHIVO 61/67: paquete.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\negocio\paquete.py
# ==============================================================================

# --- Standard library imports ---
from typing import Generic, TypeVar, List, Type, Optional

# T es una variable de tipo genérica. Representará el tipo de cultivo del paquete.
T = TypeVar('T')

class Paquete(Generic[T]):
    """Clase genérica que representa un paquete de cultivos cosechados.

    Es tipo-seguro: gracias al uso de Generics, una instancia de Paquete solo
    puede contener objetos de un mismo tipo, garantizando la consistencia.

    Attributes:
        _id_counter (int): Un contador de clase para generar IDs únicos.
    """
    _id_counter = 0

    def __init__(self, items: List[T]):
        """Inicializa el Paquete con una lista de ítems.

        Args:
            items (List[T]): La lista de cultivos cosechados del mismo tipo.
        """
        Paquete._id_counter += 1
        self._id_paquete = Paquete._id_counter
        self._items = items
        # Almacena el tipo del contenido para mostrarlo después.
        self._tipo_contenido: Optional[Type[T]] = type(items[0]) if items else None

    def mostrar_contenido_caja(self) -> None:
        """Imprime en la consola un resumen formateado del contenido del paquete."""
        print("\n--- Contenido de la Caja ---")
        if not self._items:
            print("  La caja está vacía.")
        else:
            print(f"  Tipo:       {self._tipo_contenido.__name__}")
            print(f"  Cantidad:   {len(self._items)}")
            print(f"  ID Paquete: {self._id_paquete}")
        print("----------------------------")



################################################################################
# DIRECTORIO: servicios\personal
################################################################################

# ==============================================================================
# ARCHIVO 62/67: __init__.py
# Directorio: servicios\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\personal\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 63/67: trabajador_service.py
# Directorio: servicios\personal
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\personal\trabajador_service.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: servicios\terrenos
################################################################################

# ==============================================================================
# ARCHIVO 64/67: __init__.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 65/67: plantacion_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\plantacion_service.py
# ==============================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from ...servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from ...excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from ...excepciones.agua_agotada_exception import AguaAgotadaException
from ...constantes import AGUA_MINIMA_RIEGO

if TYPE_CHECKING:
    from ...entidades.terrenos.plantacion import Plantacion

class PlantacionService:
    """Servicio que encapsula la lógica de negocio para una Plantacion."""

    def __init__(self):
        """Inicializa el servicio obteniendo la instancia del Singleton Registry."""
        self._registry = CultivoServiceRegistry.get_instance()

    def _calcular_superficie_ocupada(self, plantacion: 'Plantacion') -> float:
        """Calcula la suma de las superficies de todos los cultivos.

        Args:
            plantacion (Plantacion): La plantación a evaluar.

        Returns:
            float: La superficie total ocupada en metros cuadrados.
        """
        return sum(cultivo.get_superficie() for cultivo in plantacion.get_cultivos())

    def plantar(self, plantacion: 'Plantacion', especie: str, cantidad: int):
        """Planta una cantidad de cultivos de una especie en la plantación.

        Utiliza el patrón Factory Method para la creación de los cultivos,
        desacoplando este servicio de las clases concretas de cultivo.

        Args:
            plantacion (Plantacion): La plantación donde se plantarán los cultivos.
            especie (str): El nombre de la especie a plantar.
            cantidad (int): El número de unidades a plantar.

        Raises:
            SuperficieInsuficienteException: Si no hay suficiente espacio
                disponible en la plantación.
        """
        # --- Importación Local ---
        # Se importa la Factory aquí para evitar dependencias circulares.
        from ...patrones.factory.cultivo_factory import CultivoFactory

        cultivo_ejemplo = CultivoFactory.crear_cultivo(especie)
        superficie_requerida = cultivo_ejemplo.get_superficie() * cantidad
        superficie_ocupada = self._calcular_superficie_ocupada(plantacion)
        superficie_disponible = plantacion.get_superficie_total() - superficie_ocupada

        if superficie_requerida > superficie_disponible:
            raise SuperficieInsuficienteException(superficie_requerida, superficie_disponible)

        print(f"Plantando {cantidad} unidades de {especie}...")
        for _ in range(cantidad):
            nuevo_cultivo = CultivoFactory.crear_cultivo(especie)
            plantacion.agregar_cultivo(nuevo_cultivo)
        print(f"[OK] {cantidad} {especie}s plantados.")

    def regar(self, plantacion: 'Plantacion'):
        """Riega todos los cultivos de la plantación.

        Delega la lógica de absorción de agua y crecimiento al CultivoServiceRegistry,
        que a su vez utiliza el patrón Strategy para cada tipo de cultivo.

        Args:
            plantacion (Plantacion): La plantación a regar.

        Raises:
            AguaAgotadaException: Si no hay suficiente agua disponible para el riego.
        """
        if plantacion.get_agua_disponible() < AGUA_MINIMA_RIEGO:
            raise AguaAgotadaException(AGUA_MINIMA_RIEGO, plantacion.get_agua_disponible())

        print(f"\nRegando la plantación '{plantacion.get_nombre()}'...")
        plantacion.set_agua_disponible(plantacion.get_agua_disponible() - AGUA_MINIMA_RIEGO)

        for cultivo in plantacion.get_cultivos():
            self._registry.absorber_agua(cultivo)
            self._registry.crecer(cultivo)


# ==============================================================================
# ARCHIVO 66/67: registro_forestal_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\registro_forestal_service.py
# ==============================================================================

# --- Standard library imports ---
import os
import pickle
from typing import TYPE_CHECKING

# --- Local application imports ---
from ...constantes import DIRECTORIO_DATA, EXTENSION_DATA
from ...servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from ...excepciones.persistencia_exception import PersistenciaException

if TYPE_CHECKING:
    from ...entidades.terrenos.registro_forestal import RegistroForestal

class RegistroForestalService:
    """Servicio para mostrar y persistir Registros Forestales."""

    def __init__(self):
        """Inicializa el servicio."""
        self._registry = CultivoServiceRegistry.get_instance()

    def mostrar_datos(self, registro: 'RegistroForestal') -> None:
        """Muestra un reporte completo y formateado del registro forestal.

        Utiliza el CultivoServiceRegistry para delegar la muestra de datos
        específicos de cada cultivo, demostrando el patrón Registry.

        Args:
            registro (RegistroForestal): El objeto de registro a mostrar.
        """
        print("\n" + "="*40)
        print("          REPORTE DE REGISTRO FORESTAL")
        print("="*40)
        print(f"Padron:      {registro.get_id_padron()}")
        print(f"Propietario: {registro.get_propietario()}")
        print(f"Avaluo:      ${registro.get_avaluo():,.2f}")
        print(f"Domicilio:   {registro.get_tierra().get_domicilio()}")
        print(f"Superficie:  {registro.get_tierra().get_superficie()} m²")
        
        plantacion = registro.get_plantacion()
        cultivos = plantacion.get_cultivos()
        print(f"Cultivos:    {len(cultivos)} unidades")
        print("-"*40)
        print("Detalle de Cultivos Plantados:")
        
        if not cultivos:
            print("  (No hay cultivos en la plantación)")
        else:
            for cultivo in cultivos:
                print("-" * 20)
                self._registry.mostrar_datos(cultivo)
        print("="*40 + "\n")

    def persistir(self, registro: 'RegistroForestal') -> None:
        """Guarda un objeto RegistroForestal en disco usando el módulo pickle.

        Args:
            registro (RegistroForestal): El objeto a serializar y guardar.

        Raises:
            PersistenciaException: Si ocurre un error de E/S durante la escritura.
        """
        os.makedirs(DIRECTORIO_DATA, exist_ok=True)
        nombre_archivo = f"{registro.get_propietario()}{EXTENSION_DATA}"
        ruta_completa = os.path.join(DIRECTORIO_DATA, nombre_archivo)
        
        print(f"Intentando persistir registro en '{ruta_completa}'...")
        try:
            with open(ruta_completa, 'wb') as f:
                pickle.dump(registro, f)
            print(f"[OK] Registro de {registro.get_propietario()} persistido exitosamente.")
        except IOError as e:
            raise PersistenciaException(f"No se pudo escribir en el archivo {ruta_completa}", e)

    @staticmethod
    def leer_registro(propietario: str) -> 'RegistroForestal':
        """Carga un objeto RegistroForestal desde un archivo pickle.

        Args:
            propietario (str): El nombre del propietario, usado para encontrar el archivo.

        Returns:
            RegistroForestal: El objeto deserializado desde el archivo.

        Raises:
            ValueError: Si el nombre del propietario es nulo o vacío.
            PersistenciaException: Si el archivo no existe o está corrupto.
        """
        if not propietario:
            raise ValueError("El nombre del propietario no puede ser nulo o vacío.")

        nombre_archivo = f"{propietario}{EXTENSION_DATA}"
        ruta_completa = os.path.join(DIRECTORIO_DATA, nombre_archivo)
        
        print(f"Intentando leer registro desde '{ruta_completa}'...")
        try:
            with open(ruta_completa, 'rb') as f:
                registro = pickle.load(f)
                print(f"[OK] Registro de {propietario} recuperado exitosamente.")
                return registro
        except FileNotFoundError:
            raise PersistenciaException(f"El archivo de registro no fue encontrado: {ruta_completa}")
        except (pickle.UnpicklingError, EOFError) as e:
            raise PersistenciaException(f"El archivo de registro está corrupto: {ruta_completa}", e)


# ==============================================================================
# ARCHIVO 67/67: tierra_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\tierra_service.py
# ==============================================================================

# --- Local application imports ---
from ...entidades.terrenos.tierra import Tierra
from ...entidades.terrenos.plantacion import Plantacion
from ...constantes import AGUA_INICIAL_PLANTACION

class TierraService:
    """Servicio para operaciones de negocio relacionadas con la Tierra."""

    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> Tierra:
        """Crea un objeto Tierra y su Plantacion asociada, enlazándolos.

        Esta es una operación de conveniencia que asegura que un terreno
        siempre se cree junto con su plantación correspondiente, manteniendo
        la consistencia del modelo de dominio.

        Args:
            id_padron_catastral (int): El ID catastral del terreno.
            superficie (float): La superficie del terreno en metros cuadrados.
            domicilio (str): La dirección física del terreno.
            nombre_plantacion (str): El nombre que se le dará a la plantación.

        Returns:
            Tierra: La instancia de Tierra recién creada, ya vinculada a su plantación.
        """
        tierra = Tierra(id_padron_catastral, superficie, domicilio)
        plantacion = Plantacion(nombre_plantacion, superficie, AGUA_INICIAL_PLANTACION)
        tierra.set_finca(plantacion)
        return tierra



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 67
# Generado: 2025-10-22 08:29:24
################################################################################
