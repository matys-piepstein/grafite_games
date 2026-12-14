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
        ["online","offline"]
    )

    if parte == "online" :
        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.image("images/img.png", use_container_width=True)
            if st.button("calculadora", use_container_width=True):
                st.session_state.abrir_calc = True
                st.rerun()

        with col2:


        with col3:


