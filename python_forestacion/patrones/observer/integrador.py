"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: observable.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\observable.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/3: observer.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\observer\observer.py
# ================================================================================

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


