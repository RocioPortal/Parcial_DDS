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
