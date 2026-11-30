import streamlit as st
import random
import calculator

st.title("Bienvenidos a grafite games")

parte = st.radio(
    "donde jugar",
    ["descargar","online"]
)

if parte == "online" :
    if st.button("calculadora"):
        st.session_state.abrir_calc = True

    if st.session_state.abrir_calc:
        Calculator.ejecutar()
