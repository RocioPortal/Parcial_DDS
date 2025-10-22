# --- Standard library imports ---
import unittest
from unittest.mock import patch
import io

# --- Local application imports ---
# Usamos una ruta absoluta para asegurar que el import funcione desde el runner de tests
from python_forestacion.servicios.negocio.paquete import Paquete
from python_forestacion.entidades.cultivos.pino import Pino

class TestPaquete(unittest.TestCase):
    """
    Tests unitarios para la clase Paquete.
    Verifica la creación y la correcta visualización de su contenido.
    """

    def setUp(self):
        """Este método se ejecuta ANTES de cada test."""
        # Creamos algunos objetos de prueba (en este caso, Pinos simulados)
        self.pinos = [Pino("Test"), Pino("Test"), Pino("Test")]

    def test_creacion_paquete_con_items(self):
        """
        Verifica que un paquete se cree correctamente con ítems
        y que los atributos internos sean correctos.
        """
        print("\nEjecutando test_creacion_paquete_con_items...")
        paquete = Paquete(self.pinos)
        
        # Verificamos que los items internos son los que pasamos
        self.assertEqual(len(paquete._items), 3)
        # Verificamos que el tipo de contenido se haya detectado correctamente
        self.assertEqual(paquete._tipo_contenido, Pino)
        print("[OK]")

    def test_creacion_paquete_vacio(self):
        """
        Verifica que un paquete se pueda crear vacío sin errores.
        """
        print("\nEjecutando test_creacion_paquete_vacio...")
        paquete_vacio = Paquete([])
        
        self.assertEqual(len(paquete_vacio._items), 0)
        self.assertIsNone(paquete_vacio._tipo_contenido)
        print("[OK]")

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_mostrar_contenido_caja(self, mock_stdout):
        """
        Verifica que la salida en consola de mostrar_contenido_caja sea la esperada.
        
        Se utiliza un 'mock' para capturar la salida de 'print' y poder analizarla.
        """
        print("\nEjecutando test_mostrar_contenido_caja...")
        paquete = Paquete(self.pinos)
        paquete.mostrar_contenido_caja()
        
        # Obtenemos lo que se imprimió en la consola
        output = mock_stdout.getvalue()
        
        # Verificamos que la salida contenga la información correcta
        self.assertIn("Tipo:       Pino", output)
        self.assertIn("Cantidad:   3", output)
        print("[OK]")

# Esto permite ejecutar los tests directamente desde la terminal
if __name__ == '__main__':
    unittest.main()
