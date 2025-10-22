# --- Standard library imports ---
from abc import ABC
from typing import TYPE_CHECKING

# --- Local application imports ---
from .cultivo_service import CultivoService
from ...constantes import CRECIMIENTO_PINO, CRECIMIENTO_OLIVO

if TYPE_CHECKING:
    from ...entidades.cultivos.arbol import Arbol
    from ...entidades.cultivos.pino import Pino
    from ...entidades.cultivos.olivo import Olivo

class ArbolService(CultivoService, ABC):
    """Servicio base abstracto para operaciones específicas de Árboles."""

    def crecer(self, arbol: 'Arbol') -> None:
        """Aplica el crecimiento en altura específico para cada tipo de árbol.

        Args:
            arbol (Arbol): La instancia del árbol que va a crecer.
        """
        # Las importaciones se hacen aquí para evitar ciclos si Arbol necesitara
        # importar algo relacionado con servicios.
        from ...entidades.cultivos.pino import Pino
        from ...entidades.cultivos.olivo import Olivo

        crecimiento = 0.0
        if isinstance(arbol, Pino):
            crecimiento = CRECIMIENTO_PINO
        elif isinstance(arbol, Olivo):
            crecimiento = CRECIMIENTO_OLIVO

        if crecimiento > 0:
            nueva_altura = arbol.get_altura() + crecimiento
            arbol.set_altura(nueva_altura)
            print(f"  -> Árbol ID {arbol.get_id()} creció {crecimiento:.2f}m. Altura actual: {nueva_altura:.2f}m.")

    def mostrar_datos(self, arbol: 'Arbol') -> None:
        """Muestra los datos comunes a todos los árboles, incluyendo la altura.

        Args:
            arbol (Arbol): La instancia del árbol a mostrar.
        """
        super().mostrar_datos(arbol)
        print(f"Altura: {arbol.get_altura():.2f} m")
