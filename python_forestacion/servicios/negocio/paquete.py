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
