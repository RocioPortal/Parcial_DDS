# --- Standard library imports ---
from typing import TYPE_CHECKING

# --- Local application imports ---
from ...servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from ...excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from ...excepciones.agua_agotada_exception import AguaAgotadaException
from ...constantes import AGUA_MINIMA_RIEGO

if TYPE_CHECKING:
    from ...entidades.terrenos.plantacion import Plantacion

class PlantacionService:
    """Servicio que encapsula la lógica de negocio para una Plantacion."""

    def __init__(self):
        """Inicializa el servicio obteniendo la instancia del Singleton Registry."""
        self._registry = CultivoServiceRegistry.get_instance()

    def _calcular_superficie_ocupada(self, plantacion: 'Plantacion') -> float:
        """Calcula la suma de las superficies de todos los cultivos.

        Args:
            plantacion (Plantacion): La plantación a evaluar.

        Returns:
            float: La superficie total ocupada en metros cuadrados.
        """
        return sum(cultivo.get_superficie() for cultivo in plantacion.get_cultivos())

    def plantar(self, plantacion: 'Plantacion', especie: str, cantidad: int):
        """Planta una cantidad de cultivos de una especie en la plantación.

        Utiliza el patrón Factory Method para la creación de los cultivos,
        desacoplando este servicio de las clases concretas de cultivo.

        Args:
            plantacion (Plantacion): La plantación donde se plantarán los cultivos.
            especie (str): El nombre de la especie a plantar.
            cantidad (int): El número de unidades a plantar.

        Raises:
            SuperficieInsuficienteException: Si no hay suficiente espacio
                disponible en la plantación.
        """
        # --- Importación Local ---
        # Se importa la Factory aquí para evitar dependencias circulares.
        from ...patrones.factory.cultivo_factory import CultivoFactory

        cultivo_ejemplo = CultivoFactory.crear_cultivo(especie)
        superficie_requerida = cultivo_ejemplo.get_superficie() * cantidad
        superficie_ocupada = self._calcular_superficie_ocupada(plantacion)
        superficie_disponible = plantacion.get_superficie_total() - superficie_ocupada

        if superficie_requerida > superficie_disponible:
            raise SuperficieInsuficienteException(superficie_requerida, superficie_disponible)

        print(f"Plantando {cantidad} unidades de {especie}...")
        for _ in range(cantidad):
            nuevo_cultivo = CultivoFactory.crear_cultivo(especie)
            plantacion.agregar_cultivo(nuevo_cultivo)
        print(f"[OK] {cantidad} {especie}s plantados.")

    def regar(self, plantacion: 'Plantacion'):
        """Riega todos los cultivos de la plantación.

        Delega la lógica de absorción de agua y crecimiento al CultivoServiceRegistry,
        que a su vez utiliza el patrón Strategy para cada tipo de cultivo.

        Args:
            plantacion (Plantacion): La plantación a regar.

        Raises:
            AguaAgotadaException: Si no hay suficiente agua disponible para el riego.
        """
        if plantacion.get_agua_disponible() < AGUA_MINIMA_RIEGO:
            raise AguaAgotadaException(AGUA_MINIMA_RIEGO, plantacion.get_agua_disponible())

        print(f"\nRegando la plantación '{plantacion.get_nombre()}'...")
        plantacion.set_agua_disponible(plantacion.get_agua_disponible() - AGUA_MINIMA_RIEGO)

        for cultivo in plantacion.get_cultivos():
            self._registry.absorber_agua(cultivo)
            self._registry.crecer(cultivo)
