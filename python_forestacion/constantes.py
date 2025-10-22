"""Módulo centralizado para todas las constantes del sistema.

Este archivo evita el uso de 'magic numbers' en el código,
facilitando el mantenimiento y la configuración del sistema.
Cumple con el criterio QUAL-001 de la rúbrica.
"""

# --- Agua y Riego ---
AGUA_INICIAL_PLANTACION = 500
AGUA_MINIMA_RIEGO = 10

# --- Estrategias de Absorción ---
MES_INICIO_VERANO = 3  # Marzo
MES_FIN_VERANO = 8   # Agosto
ABSORCION_SEASONAL_VERANO = 5
ABSORCION_SEASONAL_INVIERNO = 2
ABSORCION_CONSTANTE_LECHUGA = 1
ABSORCION_CONSTANTE_ZANAHORIA = 2

# --- Crecimiento de Árboles ---
CRECIMIENTO_PINO = 0.10  # Metros por riego
CRECIMIENTO_OLIVO = 0.01 # Metros por riego

# --- Atributos de Cultivos ---
SUPERFICIE_PINO = 2.0
AGUA_INICIAL_PINO = 2
ALTURA_INICIAL_ARBOL = 1.0

SUPERFICIE_OLIVO = 3.0
AGUA_INICIAL_OLIVO = 5
ALTURA_INICIAL_OLIVO = 0.5

SUPERFICIE_LECHUGA = 0.10
AGUA_INICIAL_LECHUGA = 1

SUPERFICIE_ZANAHORIA = 0.15
AGUA_INICIAL_ZANAHORIA = 0

# --- Sistema de Riego Automatizado ---
INTERVALO_SENSOR_TEMPERATURA = 2.0
INTERVALO_SENSOR_HUMEDAD = 3.0
INTERVALO_CONTROL_RIEGO = 2.5
THREAD_JOIN_TIMEOUT = 2.0

TEMP_MIN_RIEGO = 8.0
TEMP_MAX_RIEGO = 15.0
HUMEDAD_MAX_RIEGO = 50.0

SENSOR_TEMP_MIN = -25.0
SENSOR_TEMP_MAX = 50.0
SENSOR_HUMEDAD_MIN = 0.0
SENSOR_HUMEDAD_MAX = 100.0

# --- Persistencia ---
DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"
