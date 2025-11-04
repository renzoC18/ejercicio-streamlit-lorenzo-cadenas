import unittest
from src.validez import validar_usuario

class TestValidarUsuario(unittest.TestCase):
    def test_validar_usuario_cuando_usuario_es_valido(self):
        resultado = validar_usuario("usuario1")
        self.assertTrue(resultado)

    def test_validar_usuario_cuando_usuario_es_vacio(self):
        resultado = validar_usuario("")
        self.assertFalse(resultado)

    def test_validar_usuario_cuando_usuario_es_none(self):
        resultado = validar_usuario(None)
        self.assertFalse(resultado)

    def test_validar_usuario_cuando_usuario_tiene_espacios(self):
        resultado = validar_usuario("   ")
        self.assertTrue(resultado)