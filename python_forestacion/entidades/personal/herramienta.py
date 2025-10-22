class Herramienta:
    """Entidad que representa una herramienta de trabajo.

    Contiene información básica sobre una herramienta, incluyendo su ID,
    nombre y si posee una certificación de Higiene y Seguridad (H&S).
    """
    def __init__(self, id_herramienta: int, nombre: str, certificado_hys: bool):
        """Inicializa una nueva instancia de Herramienta.

        Args:
            id_herramienta (int): El identificador único de la herramienta.
            nombre (str): El nombre de la herramienta (ej. "Pala", "Tractor").
            certificado_hys (bool): True si la herramienta tiene certificación H&S.
        """
        self._id_herramienta = id_herramienta
        self._nombre = nombre
        self._certificado_hys = certificado_hys

    def get_id_herramienta(self) -> int:
        """Retorna el ID único de la herramienta.

        Returns:
            int: El ID de la herramienta.
        """
        return self._id_herramienta

    def get_nombre(self) -> str:
        """Retorna el nombre de la herramienta.

        Returns:
            str: El nombre de la herramienta.
        """
        return self._nombre

    def tiene_certificado(self) -> bool:
        """Verifica si la herramienta cuenta con certificación de H&S.

        Returns:
            bool: True si está certificada, False en caso contrario.
        """
        return self._certificado_hys

