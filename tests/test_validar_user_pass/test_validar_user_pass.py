import unittest
from src.validez import validar_user_pass

class TestValidarUserPass(unittest.TestCase):
    def setUp(self):
        self.usuarios_validos = {
            "usuario1": "Password123",
            "usuario2": "Secure456",
            "usuario3": "MyPass789"
        }

    def test_validar_user_pass_cuando_usuario_y_contrasena_son_validos(self):
        resultado = validar_user_pass("usuario1", "Password123", self.usuarios_validos)
        self.assertTrue(resultado)

    def test_validar_user_pass_cuando_usuario_es_invalido(self):
        resultado = validar_user_pass("usuario_invalido", "Password123", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_contrasena_es_invalida(self):
        resultado = validar_user_pass("usuario1", "ContrasenaIncorrecta", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_ambos_son_invalidos(self):
        resultado = validar_user_pass("usuario_invalido", "ContrasenaIncorrecta", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_usuario_es_vacio(self):
        resultado = validar_user_pass("", "Password123", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_contrasena_es_vacia(self):
        resultado = validar_user_pass("usuario1", "", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_ambos_son_vacios(self):   
        resultado = validar_user_pass("", "", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_usuario_tiene_mayusculas(self):
        resultado = validar_user_pass("Usuario1", "Password123", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_contrasena_tiene_espacios(self):
        resultado = validar_user_pass("usuario1", " Password123 ", self.usuarios_validos)
        self.assertFalse(resultado)

    def test_validar_user_pass_cuando_usuario_y_contrasena_son_numericos(self):
        self.usuarios_validos["12345"] = "67890"
        resultado = validar_user_pass("12345", "67890", self.usuarios_validos)
        self.assertTrue(resultado) 

    def test_validar_user_pass_cuando_usuario_es_none(self):
        resultado = validar_user_pass(None, "Password123", self.usuarios_validos)
        self.assertFalse(resultado)
        
    def test_validar_user_pass_cuando_contrasena_es_none(self):
        resultado = validar_user_pass("usuario1", None, self.usuarios_validos)
        self.assertFalse(resultado)
        
    def test_validar_user_pass_cuando_ambos_son_none(self):
        resultado = validar_user_pass(None, None, self.usuarios_validos)
        self.assertFalse(resultado)


