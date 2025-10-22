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
