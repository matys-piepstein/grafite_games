import streamlit as st
import random
import calculator
import ahorcado

if "abrir_calc" not in st.session_state:
    st.session_state.abrir_calc = False

if "abrir_aho" not in st.session_state:
    st.session_state.abrir_aho = False

if "abrir_gm" not in st.session_state:
    st.session_state.abrir_gm = False



if st.session_state.abrir_calc:
    if st.button("Cerrar"):
        st.session_state.abrir_calc = False
        st.rerun()
    calculator.ejecutar()

elif st.session_state.abrir_aho:
    if st.button("Cerrar"):
        st.session_state.abrir_aho = False
        st.rerun()
    ahorcado.inicio()


else:
    st.title("Bienvenidos a grafite games")

    def cerrar():
        if st.button("Cerrar"):
            st.session_state.abrir_calc = False
            st.rerun()

    parte = st.radio(
        "Donde jugar:",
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
            with st.container(border=True):
                st.image("images/de.jpg", use_container_width=True)
            if st.button("ahorcado", use_container_width=True):
                st.session_state.abrir_aho = True
                st.rerun()

        with col3:
            pass

    elif parte == "offline":
        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.image("images/hh.png", use_container_width=True)
            if st.button("Stellar Reaction", use_container_width=True):
                import requests
                import streamlit as st

                FILE_ID = "TU_FILE_ID"
                url = f"https://google.com{FILE_ID}"

                @st.cache_data(show_spinner="Descargando archivo...")
                def fetch_drive_file(file_id: str) -> bytes:
                    resp = requests.get(
                        f"https://google.com{file_id}",
                        timeout=60,
                    )
                    resp.raise_for_status()
                    return resp.content

                data = fetch_drive_file(FILE_ID)
                st.download_button(
                    label="Descargar archivo de Godot",
                    data=data,
                    file_name="juego_godot.zip",
                    mime="application/zip",
                )


        with col2:
            pass

        with col3:
            pass
