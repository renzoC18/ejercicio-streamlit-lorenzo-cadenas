import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def validar_pass(passw):
    if len(passw) < 8 or not any(char.isdigit() for char in passw):
        return False
    return True

def validar_usuario(usuario):
    if usuario == "" or usuario is None:
        return False
    return True

def validar_user_pass(usuario, passw, usuarios_validos):
    return usuario in usuarios_validos and usuarios_validos[usuario] == passw