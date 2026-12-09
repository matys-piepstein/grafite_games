import streamlit as st
import random
import calculator

def cerrar():
    if st.button("Cerrar"):
        st.session_state.abrir_calc = False
        st.rerun()

if st.session_state.abrir_calc:
    calculator.ejecutar()
    st.rerun()


else:
    st.title("Bienvenidos a grafite games")

    def cerrar():
        if st.button("Cerrar"):
            st.session_state.abrir_calc = False
            st.rerun()

    if "abrir_calc" not in st.session_state:
        st.session_state.abrir_calc = False

    parte = st.radio(
        "donde jugar",
        ["online","ofline"]
    )

    if parte == "online" :
        if st.button("calculadora"):
            st.session_state.abrir_calc = True

