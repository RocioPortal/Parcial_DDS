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
