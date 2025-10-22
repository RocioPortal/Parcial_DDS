"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\control
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\control\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: control_riego_task.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\control\control_riego_task.py
# ================================================================================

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


