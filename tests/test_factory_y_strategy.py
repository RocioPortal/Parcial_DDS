# --- Standard library imports ---
import unittest
from datetime import date

# --- Local application imports ---
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy

class TestFactoryYStrategy(unittest.TestCase):
    """
    Tests unitarios para el Patrón Factory y el Patrón Strategy.
    """

    def test_factory_crea_cultivos_correctos(self):
        """Verifica que la CultivoFactory cree los tipos de objeto correctos."""
        print("\nEjecutando test_factory_crea_cultivos_correctos...")
        
        # Probamos que cada string produzca la clase correcta
        self.assertIsInstance(CultivoFactory.crear_cultivo("Pino"), Pino)
        self.assertIsInstance(CultivoFactory.crear_cultivo("Olivo"), Olivo)
        self.assertIsInstance(CultivoFactory.crear_cultivo("Lechuga"), Lechuga)
        self.assertIsInstance(CultivoFactory.crear_cultivo("Zanahoria"), Zanahoria)
        
        # Probamos que una especie inválida lance un error
        with self.assertRaises(ValueError):
            CultivoFactory.crear_cultivo("Tomate")
        print("[OK]")

    def test_strategy_seasonal_verano(self):
        """Verifica que la estrategia estacional devuelva 5L en verano."""
        print("\nEjecutando test_strategy_seasonal_verano...")
        strategy = AbsorcionSeasonalStrategy()
        fecha_verano = date(2025, 7, 15)  # Julio es verano en el hemisferio norte
        
        # Creamos un 'dummy' pino solo para pasarlo como argumento
        pino = Pino("Test")
        absorcion = strategy.calcular_absorcion(fecha_verano, 25.0, 30.0, pino)
        
        self.assertEqual(absorcion, 5)
        print("[OK]")

    def test_strategy_seasonal_invierno(self):
        """Verifica que la estrategia estacional devuelva 2L en invierno."""
        print("\nEjecutando test_strategy_seasonal_invierno...")
        strategy = AbsorcionSeasonalStrategy()
        fecha_invierno = date(2025, 12, 15) # Diciembre es invierno
        
        pino = Pino("Test")
        absorcion = strategy.calcular_absorcion(fecha_invierno, 5.0, 60.0, pino)
        
        self.assertEqual(absorcion, 2)
        print("[OK]")

    def test_strategy_constante(self):
        """Verifica que la estrategia constante devuelva siempre el mismo valor."""
        print("\nEjecutando test_strategy_constante...")
        strategy = AbsorcionConstanteStrategy(1) # Estrategia para Lechuga
        
        fecha_cualquiera = date.today()
        lechuga = Lechuga("Test")
        absorcion = strategy.calcular_absorcion(fecha_cualquiera, 20.0, 50.0, lechuga)
        
        self.assertEqual(absorcion, 1)
        print("[OK]")

if __name__ == '__main__':
    unittest.main()
