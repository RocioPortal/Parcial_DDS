"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\plantacion_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: registro_forestal_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\registro_forestal_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/4: tierra_service.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\servicios\terrenos\tierra_service.py
# ================================================================================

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


