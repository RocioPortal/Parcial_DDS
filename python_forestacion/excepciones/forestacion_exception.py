class ForestacionException(Exception):
    """Clase base para todas las excepciones personalizadas del sistema.

    Permite encapsular un mensaje amigable para el usuario y un mensaje
    técnico opcional para depuración.
    """
    def __init__(self, user_message: str, technical_message: str = ""):
        """Inicializa la excepción.

        Args:
            user_message (str): El mensaje a mostrar al usuario final.
            technical_message (str, optional): Un mensaje con detalles técnicos
                para desarrolladores o logs. Defaults to "".
        """
        super().__init__(user_message)
        self._user_message = user_message
        self._technical_message = technical_message

    def get_user_message(self) -> str:
        """Retorna el mensaje destinado al usuario final.

        Returns:
            str: Un mensaje claro y conciso sobre el error.
        """
        return self._user_message

    def get_full_message(self) -> str:
        """Retorna el mensaje completo, incluyendo el detalle técnico si existe.

        Returns:
            str: El mensaje de usuario combinado con el mensaje técnico.
        """
        if self._technical_message:
            return f"{self._user_message} (Detalle técnico: {self._technical_message})"
        return self._user_message
