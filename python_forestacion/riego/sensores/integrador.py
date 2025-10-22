"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: humedad_reader_task.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores\humedad_reader_task.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/3: temperatura_reader_task.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\riego\sensores\temperatura_reader_task.py
# ================================================================================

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


