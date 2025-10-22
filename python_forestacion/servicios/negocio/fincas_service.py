# --- Standard library imports ---
from typing import Dict, Type, List

# --- Local application imports ---
from .paquete import Paquete
from ...entidades.terrenos.registro_forestal import RegistroForestal
from ...entidades.cultivos.cultivo import Cultivo

class FincasService:
    """Servicio de alto nivel para gestionar un conjunto de fincas.

    Este servicio actúa como un gestor central para todas las propiedades
    (Registros Forestales) en el sistema, proveyendo operaciones de negocio
    que pueden afectar a una o varias fincas.
    """
    def __init__(self):
        """Inicializa el servicio de fincas."""
        self._fincas: Dict[int, RegistroForestal] = {}

    def add_finca(self, registro: RegistroForestal) -> None:
        """Agrega una finca (RegistroForestal) al servicio para su gestión.

        Args:
            registro (RegistroForestal): El objeto de registro completo de la finca.
        """
        self._fincas[registro.get_id_padron()] = registro
        print(f"[FincasService] Finca con padrón {registro.get_id_padron()} agregada.")

    def buscar_finca(self, id_padron: int) -> RegistroForestal:
        """Busca y devuelve una finca por su ID de padrón.

        Args:
            id_padron (int): El número de padrón catastral de la finca.

        Returns:
            RegistroForestal: El objeto de registro correspondiente.

        Raises:
            ValueError: Si no se encuentra ninguna finca con el padrón especificado.
        """
        finca = self._fincas.get(id_padron)
        if not finca:
            raise ValueError(f"No se encontró ninguna finca con el padrón {id_padron}.")
        return finca

    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        """Fumiga la plantación completa de una finca específica.

        Args:
            id_padron (int): El ID de la finca a fumigar.
            plaguicida (str): El nombre del producto a aplicar.
        """
        finca = self.buscar_finca(id_padron)
        print(f"\nFumigando la plantación '{finca.get_plantacion().get_nombre()}' con: {plaguicida}...")

    def cosechar_yempaquetar(self, tipo_cultivo: Type[Cultivo]) -> Paquete:
        """Cosecha todos los cultivos de un tipo específico en todas las fincas.

        Busca en todas las fincas gestionadas, recolecta los cultivos del tipo
        especificado, los elimina de sus plantaciones de origen y los devuelve
        en un Paquete tipo-seguro.

        Args:
            tipo_cultivo (Type[Cultivo]): La clase del cultivo a cosechar (ej. Pino, Lechuga).

        Returns:
            Paquete: Un paquete que contiene todos los cultivos cosechados.
        """
        print(f"\nIniciando cosecha de '{tipo_cultivo.__name__}' en todas las fincas...")
        cultivos_cosechados: List[Cultivo] = []

        for finca in self._fincas.values():
            plantacion = finca.get_plantacion()
            cultivos_en_plantacion = plantacion.get_cultivos()
            
            cultivos_a_cosechar = [
                c for c in cultivos_en_plantacion if isinstance(c, tipo_cultivo)
            ]
            
            if cultivos_a_cosechar:
                print(f"  - Cosechando {len(cultivos_a_cosechar)} de '{tipo_cultivo.__name__}' en la finca '{plantacion.get_nombre()}'")
                cultivos_cosechados.extend(cultivos_a_cosechar)
                plantacion.remover_cultivos(cultivos_a_cosechar)
        
        print(f"[OK] Cosecha de {tipo_cultivo.__name__} finalizada. Total: {len(cultivos_cosechados)} unidades.")
        return Paquete(cultivos_cosechados)
