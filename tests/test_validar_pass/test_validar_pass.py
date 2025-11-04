import unittest
from src.validez import validar_pass

class TestValidarPass(unittest.TestCase):
    def test_validar_pass_cuando_contrasena_es_valida(self):
        resultado = validar_pass("Password123")
        self.assertTrue(resultado)

    def test_validar_pass_cuando_contrasena_es_muy_corta(self):
        resultado = validar_pass("Pass1")
        self.assertFalse(resultado)

    def test_validar_pass_cuando_contrasena_no_tiene_numeros(self):
        resultado = validar_pass("Password")
        self.assertFalse(resultado)

    def test_validar_pass_cuando_contrasena_es_vacia(self):
        resultado = validar_pass("")
        self.assertFalse(resultado)

    def test_validar_pass_cuando_contrasena_tiene_solo_numeros(self):
        resultado = validar_pass("12345678")
        self.assertTrue(resultado)