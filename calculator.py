import streamlit as st

def calculo(num1, op, num2):
    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return num1 * num2
    elif op == "/":
        if num2 == 0:
            return "Error: No se puede dividir entre cero"
        return num1 / num2
    elif op == "^":
        return num1 ** num2

def ejecutar():
    st.header("Calculadora")


    num1 = st.number_input("Introduce el primer número:", value=0.0)
    op = st.selectbox("Introduce la operación:", ["+", "-", "*", "/","^"])
    num2 = st.number_input("Introduce el segundo número:", value=0.0)

    if st.button("Calcular"):
        res = calculo(num1, op, num2)
        st.success(f"Resultado: {res}")

