import unittest
from src.modelo.Tablero import Tablero

class TestTablero(unittest.TestCase):
    def test_obtener(self):
        t = Tablero(4, 4, 0)
        self.assertEqual (t.obtener(0, 0).fila, 0)
        self.assertIsNone (t.obtener(-1, 0))
        self.assertIsNone (t.obtener (0, 4)) 
if __name__ == '__main__':
    unittest.main()
