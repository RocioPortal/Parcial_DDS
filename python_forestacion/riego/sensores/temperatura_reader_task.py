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
