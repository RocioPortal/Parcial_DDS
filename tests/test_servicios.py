# --- Standard library imports ---
import unittest
from datetime import date

# --- Local application imports ---
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException

class TestServicios(unittest.TestCase):
    """
    Tests unitarios para la lógica de negocio en los Servicios.
    """

    def setUp(self):
        """Prepara los objetos necesarios para cada test."""
        self.plantacion_service = PlantacionService()
        self.trabajador_service = TrabajadorService()
        # Creamos una plantación con 100m² y 500L de agua
        self.plantacion = Plantacion("Finca de Prueba", 100.0, 500)

    def test_plantar_exitoso(self):
        """Verifica que se puedan plantar cultivos si hay superficie."""
        print("\nEjecutando test_plantar_exitoso...")
        cultivos_antes = len(self.plantacion.get_cultivos())
        self.plantacion_service.plantar(self.plantacion, "Pino", 10)
        cultivos_despues = len(self.plantacion.get_cultivos())
        self.assertEqual(cultivos_despues, cultivos_antes + 10)
        print("[OK]")

    def test_plantar_sin_superficie_lanza_excepcion(self):
        """Verifica que se lance SuperficieInsuficienteException si no hay espacio."""
        print("\nEjecutando test_plantar_sin_superficie_lanza_excepcion...")
        # Intentamos plantar 100 pinos (requiere 200m²), pero solo tenemos 100m²
        with self.assertRaises(SuperficieInsuficienteException):
            self.plantacion_service.plantar(self.plantacion, "Pino", 100)
        print("[OK]")

    def test_regar_sin_agua_lanza_excepcion(self):
        """Verifica que se lance AguaAgotadaException si no hay agua."""
        print("\nEjecutando test_regar_sin_agua_lanza_excepcion...")
        self.plantacion.set_agua_disponible(5) # Menos de los 10L requeridos
        with self.assertRaises(AguaAgotadaException):
            self.plantacion_service.regar(self.plantacion)
        print("[OK]")
        
    def test_trabajador_sin_apto_no_trabaja(self):
        """Verifica que un trabajador sin apto médico no pueda ejecutar tareas."""
        print("\nEjecutando test_trabajador_sin_apto_no_trabaja...")
        trabajador = Trabajador(123, "Test", [])
        herramienta = Herramienta(1, "Pala", True)
        resultado = self.trabajador_service.trabajar(trabajador, date.today(), herramienta)
        self.assertFalse(resultado)
        print("[OK]")

    def test_trabajador_con_apto_trabaja(self):
        """Verifica que un trabajador con apto médico sí pueda ejecutar tareas."""
        print("\nEjecutando test_trabajador_con_apto_trabaja...")
        trabajador = Trabajador(123, "Test", [])
        self.trabajador_service.asignar_apto_medico(trabajador, True, date.today(), "OK")
        herramienta = Herramienta(1, "Pala", True)
        resultado = self.trabajador_service.trabajar(trabajador, date.today(), herramienta)
        self.assertTrue(resultado)
        print("[OK]")

if __name__ == '__main__':
    unittest.main()
