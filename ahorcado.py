import random
import streamlit as st

def inicio():
    palabras = [
        'arcoiris', 'computadora', 'ciencia', 'programacion',
         'matematicas', 'jugador', 'condicion',
        'reverso', 'agua', 'tablero', 'genios','camion','casa','perro','universo',
        'algoritmo', 'variable', 'codigo', 'pantalla', 'teclado', 'robot', 'galaxia',
        'planeta', 'estrella', 'laboratorio', 'experimento', 'geometria', 'logica', 'estrategia',
         'partida', 'nivel', 'bosque', 'oceano', 'nube', 'tormenta', 'puente', 'ciudad', 'jardin',
           'pajaro', 'brujula', 'motor', 'energia', 'espejo', 'mapa',
        'arcoiris', 'computadora', 'ciencia', 'programacion',
        'arcoiris', 'computadora', 'ciencia', 'programacion',
        'python', 'matematicas', 'jugador', 'condicion',
        'reverso', 'agua', 'tablero', 'genios','camion','perro','universo',
        'algoritmo', 'variable', 'codigo', 'pantalla', 'teclado', 'robot', 'galaxia',
        'planeta', 'estrella', 'laboratorio', 'experimento', 'geometria', 'logica', 'estrategia',
         'partida', 'nivel', 'bosque', 'oceano', 'tormenta', 'puente', 'ciudad', 'jardin',
          'gato', 'pajaro', 'brujula', 'motor', 'energia', 'espejo',
        'python', 'matematicas', 'jugador', 'condicion',
        'reverso', 'agua', 'tablero', 'genios','camion','casa','perro','universo',
        'algoritmo', 'variable', 'codigo', 'pantalla', 'teclado', 'robot', 'galaxia',
        'planeta', 'estrella', 'laboratorio', 'experimento', 'geometria', 'logica', 'estrategia',
         'partida', 'nivel', 'bosque', 'oceano', 'nube', 'tormenta', 'puente', 'ciudad', 'jardin',
          'gato', 'pajaro', 'brujula', 'motor', 'energia', 'espejo', 'mapa','pajero'
    ]

    if "palabra" not in st.session_state:
        st.session_state.palabra = random.choice(palabras)
        st.session_state.letras_usadas = ''
        st.session_state.intentos = 15

    palabra = st.session_state.palabra
    letras_usadas = st.session_state.letras_usadas
    intentos = st.session_state.intentos

    st.write("\nAdivina las letras")

    if intentos > 0:

        fallos = 0
        linea = ""

        for letra in palabra:
            if letra in letras_usadas:
                linea += letra + " "
            else:
                linea += "_ "
                fallos += 1

        st.write(linea)

        if fallos == 0:
            st.write("¡Ganaste!")
            st.write("Nueva partida")
            del st.session_state.palabra
            inicio()
            return

        with st.form("turno", clear_on_submit=True):
            intento = st.text_input("Adivina una letra: ").lower()
            enviar = st.form_submit_button("Probar")

        if not enviar:
            return

        if len(intento) != 1:
            st.write("Por favor, introduce una sola letra.")
            return

        if intento in letras_usadas:
            st.write("Ya habías probado esa letra.")
            return

        st.session_state.letras_usadas += intento

        if intento not in palabra:
            st.session_state.intentos -= 1
            st.write("Incorrecto")
            st.write("Tienes", st.session_state.intentos, "intentos más")

            if st.session_state.intentos == 0:
                st.write("Perdiste")
                st.write("La palabra era:", palabra)
                st.write("nueva partida")
                del st.session_state.palabra
                inicio()
        else:
            st.rerun()
