"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\factory
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\factory\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: cultivo_factory.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\patrones\factory\cultivo_factory.py
# ================================================================================

# --- Standard library imports ---
from typing import TYPE_CHECKING, Dict, Callable

# --- Local application imports ---
# Usamos TYPE_CHECKING para tener el tipado sin causar importaciones circulares
if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo
    from ...entidades.cultivos.pino import Pino
    from ...entidades.cultivos.olivo import Olivo
    from ...entidades.cultivos.lechuga import Lechuga
    from ...entidades.cultivos.zanahoria import Zanahoria

class CultivoFactory:
    """Implementa el patrón Factory Method para la creación de cultivos.

    Esta clase centraliza la lógica de instanciación de los diferentes tipos
    de cultivos, desacoplando al código cliente (como los servicios) de las
    clases concretas.
    """

    # --- Métodos privados de creación ---

    @staticmethod
    def _crear_pino() -> 'Pino':
        """Crea una instancia de Pino con valores por defecto."""
        from ...entidades.cultivos.pino import Pino
        return Pino(variedad="Parana")

    @staticmethod
    def _crear_olivo() -> 'Olivo':
        """Crea una instancia de Olivo con valores por defecto."""
        from ...entidades.cultivos.olivo import Olivo
        from ...entidades.cultivos.tipo_aceituna import TipoAceituna
        return Olivo(tipo_aceituna=TipoAceituna.ARBEQUINA)

    @staticmethod
    def _crear_lechuga() -> 'Lechuga':
        """Crea una instancia de Lechuga con valores por defecto."""
        from ...entidades.cultivos.lechuga import Lechuga
        return Lechuga(variedad="Crespa")

    @staticmethod
    def _crear_zanahoria() -> 'Zanahoria':
        """Crea una instancia de Zanahoria con valores por defecto."""
        from ...entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria(es_baby=False)

    # --- Método público de la Fábrica ---

    @staticmethod
    def crear_cultivo(especie: str) -> 'Cultivo':
        """Método de fábrica que crea una instancia de un cultivo basado en la especie.

        Utiliza un diccionario para mapear nombres de especies a sus respectivos
        métodos de creación, lo que facilita la extensibilidad del sistema.

        Args:
            especie (str): El nombre de la especie a crear ("Pino", "Olivo", etc.).

        Returns:
            Cultivo: Una instancia de una subclase concreta de Cultivo.

        Raises:
            ValueError: Si la especie solicitada es desconocida y no está en el
                diccionario de fábricas.
        """
        factories: Dict[str, Callable[[], 'Cultivo']] = {
            "Pino": CultivoFactory._crear_pino,
            "Olivo": CultivoFactory._crear_olivo,
            "Lechuga": CultivoFactory._crear_lechuga,
            "Zanahoria": CultivoFactory._crear_zanahoria
        }

        factory_method = factories.get(especie)
        if not factory_method:
            raise ValueError(f"Especie de cultivo desconocida: {especie}")

        return factory_method()


