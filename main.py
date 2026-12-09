import streamlit as st
import random
import calculator

if "abrir_calc" not in st.session_state:
    st.session_state.abrir_calc = False

if st.session_state.abrir_calc:
    if st.button("Cerrar"):
        st.session_state.abrir_calc = False
        st.rerun()
    calculator.ejecutar()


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
            st.rerun()

