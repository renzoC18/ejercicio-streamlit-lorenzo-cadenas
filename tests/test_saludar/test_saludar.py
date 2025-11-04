import unittest

from src.my_library import saludar

class TestSaludar(unittest.TestCase):
    def test_saludar_cuando_nombre_es_string(self):
        resultado = saludar("Carlos")
        self.assertEqual(resultado, "Hola, Carlos!")

    def test_saludar_cuando_nombre_es_vacio(self):
        resultado = saludar("")
        self.assertEqual(resultado, "Hola, !")

    def test_saludar_cuando_nombre_es_numerico(self):
        resultado = saludar(123)
        self.assertEqual(resultado, "Hola, 123!")

    def test_saludar_cuando_nombre_es_none(self):
        resultado = saludar(None)
        self.assertEqual(resultado, "Hola, None!")