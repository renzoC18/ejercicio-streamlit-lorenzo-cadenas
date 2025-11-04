import streamlit as st
from src.validez import validar_contraseña, validar_usuario, validar_user_pass

st.title("Mi Aplicación Streamlit")

usuario = st.text_input("Ingresa tu usuario:")
passw = st.text_input("Ingresa tu contraseña:", type="password")
usuarios_validos = {"Admin": "admin2024"}

if st.button("Login"):
    if not validar_contraseña(passw):
        st.error("La contraseña debe tener al menos 8 caracteres y un número")
    elif not validar_usuario(usuario):
        st.warning("Por favor, ingresa tu usuario.")
    elif validar_user_pass(usuario, passw, usuarios_validos):
        st.session_state["usuario"] = usuario
        st.success(f"Bienvenido, {usuario}")
        st.switch_page("pages/dashboard.py")
    else:
        st.error("Usuario o contraseña incorrectos")