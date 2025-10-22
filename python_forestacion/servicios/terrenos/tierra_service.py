# --- Local application imports ---
from ...entidades.terrenos.tierra import Tierra
from ...entidades.terrenos.plantacion import Plantacion
from ...constantes import AGUA_INICIAL_PLANTACION

class TierraService:
    """Servicio para operaciones de negocio relacionadas con la Tierra."""

    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str
    ) -> Tierra:
        """Crea un objeto Tierra y su Plantacion asociada, enlazándolos.

        Esta es una operación de conveniencia que asegura que un terreno
        siempre se cree junto con su plantación correspondiente, manteniendo
        la consistencia del modelo de dominio.

        Args:
            id_padron_catastral (int): El ID catastral del terreno.
            superficie (float): La superficie del terreno en metros cuadrados.
            domicilio (str): La dirección física del terreno.
            nombre_plantacion (str): El nombre que se le dará a la plantación.

        Returns:
            Tierra: La instancia de Tierra recién creada, ya vinculada a su plantación.
        """
        tierra = Tierra(id_padron_catastral, superficie, domicilio)
        plantacion = Plantacion(nombre_plantacion, superficie, AGUA_INICIAL_PLANTACION)
        tierra.set_finca(plantacion)
        return tierra
