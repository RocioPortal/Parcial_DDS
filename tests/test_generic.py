# --- Standard library imports ---
import unittest
from datetime import date
from unittest.mock import patch
import io

# --- Local application imports ---
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy

class TestCoberturaAvanzada(unittest.TestCase):
    """
    Tests adicionales para aumentar la cobertura y probar getters y
    métodos de visualización.
    """

    def test_entidad_tarea_getters_y_estado(self):
        """
        Cubre los métodos de la entidad Tarea.
        """
        print("\nEjecutando test_entidad_tarea_getters_y_estado...")
        fecha = date.today()
        tarea = Tarea(10, fecha, "Test Tarea")
        
        self.assertEqual(tarea.get_id_tarea(), 10)
        self.assertEqual(tarea.get_fecha_programada(), fecha)
        self.assertEqual(tarea.get_descripcion(), "Test Tarea")
        self.assertFalse(tarea.esta_completada())
        
        tarea.marcar_como_completada()
        self.assertTrue(tarea.esta_completada())
        print("[OK]")
        
    def test_arbol_service_crecer(self):
        """
        Cubre la lógica del método 'crecer' en ArbolService.
        """
        print("\nEjecutando test_arbol_service_crecer...")
        # Creamos una instancia directa del servicio para probarlo
        arbol_service = ArbolService(AbsorcionSeasonalStrategy())
        pino = Pino("Pino de prueba")
        altura_inicial = pino.get_altura()
        
        arbol_service.crecer(pino)
        
        altura_final = pino.get_altura()
        
        # Verificamos que la altura haya aumentado
        self.assertGreater(altura_final, altura_inicial)
        print("[OK]")

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_arbol_service_mostrar_datos(self, mock_stdout):
        """
        Cubre el método 'mostrar_datos' y verifica su salida en consola.
        """
        print("\nEjecutando test_arbol_service_mostrar_datos...")
        arbol_service = ArbolService(AbsorcionSeasonalStrategy())
        pino = Pino("Pino de prueba")
        
        arbol_service.mostrar_datos(pino)
        
        output = mock_stdout.getvalue()
        
        # Verificamos que la salida contenga la información esperada
        self.assertIn("Cultivo: Pino", output)
        self.assertIn("Altura:", output)
        print("[OK]")

if __name__ == '__main__':
    unittest.main()
