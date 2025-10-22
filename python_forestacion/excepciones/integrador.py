"""
Archivo integrador generado automaticamente
Directorio: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones
Fecha: 2025-10-22 08:29:24
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/6: agua_agotada_exception.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\agua_agotada_exception.py
# ================================================================================

# --- Local application imports ---
from .forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente agua para realizar una operación de riego."""

    def __init__(self, requerida: int, disponible: int):
        """Inicializa la excepción.

        Args:
            requerida (int): La cantidad de agua que se necesitaba.
            disponible (int): La cantidad de agua que había disponible.
        """
        msg = f"Agua agotada. Requerida: {requerida}L, Disponible: {disponible}L."
        super().__init__(msg)


# ================================================================================
# ARCHIVO 3/6: forestacion_exception.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\forestacion_exception.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/6: mensajes_exception.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\mensajes_exception.py
# ================================================================================

"""
Módulo para centralizar los mensajes de error utilizados en las excepciones.

Esta práctica ayuda a mantener la consistencia en la comunicación con el
usuario y facilita la internacionalización (traducción) del sistema en
el futuro.
"""

# Mensajes de error de validación de entidades
AGUA_NEGATIVA = "La cantidad de agua no puede ser negativa."
SUPERFICIE_NO_POSITIVA = "La superficie debe ser un valor positivo."
ALTURA_NEGATIVA = "La altura no puede ser negativa."

# Mensajes de error de servicios
PROPIETARIO_NULO_O_VACIO = "El nombre del propietario no puede ser nulo o vacío."

# Mensajes de error de Factory
ESPECIE_DESCONOCIDA = "Especie de cultivo desconocida: {especie}"


# ================================================================================
# ARCHIVO 5/6: persistencia_exception.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\persistencia_exception.py
# ================================================================================

# --- Local application imports ---
from .forestacion_exception import ForestacionException

class PersistenciaException(ForestacionException):
    """Excepción lanzada cuando ocurre un error al leer o escribir en disco."""

    def __init__(self, message: str, original_exception: Exception = None):
        """Inicializa la excepción.

        Args:
            message (str): Mensaje descriptivo del error de persistencia.
            original_exception (Exception, optional): La excepción original
                capturada (ej. FileNotFoundError, IOError) para trazabilidad.
                Defaults to None.
        """
        super().__init__(f"Error de persistencia: {message}", str(original_exception))


# ================================================================================
# ARCHIVO 6/6: superficie_insuficiente_exception.py
# Ruta: C:\Users\thinkpad\Documents\DiseñoDeSistemas\ParcialMendoza\.\python_forestacion\excepciones\superficie_insuficiente_exception.py
# ================================================================================

# --- Local application imports ---
from .forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    """Excepción lanzada cuando no hay suficiente superficie para plantar."""

    def __init__(self, requerida: float, disponible: float):
        """Inicializa la excepción.

        Args:
            requerida (float): La superficie que se intentó ocupar.
            disponible (float): La superficie que realmente quedaba.
        """
        msg = f"No hay superficie suficiente. Requerida: {requerida:.2f} m², Disponible: {disponible:.2f} m²."
        super().__init__(msg)
        self._requerida = requerida
        self._disponible = disponible

    def get_superficie_requerida(self) -> float:
        """Retorna la superficie que era requerida para la operación.

        Returns:
            float: Superficie requerida en metros cuadrados.
        """
        return self._requerida

    def get_superficie_disponible(self) -> float:
        """Retorna la superficie que estaba disponible en ese momento.

        Returns:
            float: Superficie disponible en metros cuadrados.
        """
        return self._disponible


