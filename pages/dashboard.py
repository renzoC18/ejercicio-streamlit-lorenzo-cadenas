import streamlit as st
from src.my_library import saludar

# Comprobar si el usuario está logueado
if "usuario" not in st.session_state:
    st.warning("Por favor, inicia sesión primero.")
    st.stop()

st.title("Dashboard")
st.write(saludar(st.session_state["usuario"]))

if st.button("Cerrar sesión"):
    del st.session_state["usuario"]
    st.switch_page("app.py")