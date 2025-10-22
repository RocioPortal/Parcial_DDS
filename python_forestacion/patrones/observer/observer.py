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
