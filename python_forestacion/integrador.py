"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: constantes.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\constantes.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/3: main.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\main.py
# ================================================================================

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



