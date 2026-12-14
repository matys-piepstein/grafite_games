def inicio()
    import random

    nombre = input("¿Cómo te llamas? ")
    print("¡Buena suerte!", nombre)

    palabras = [
        'arcoiris', 'computadora', 'ciencia', 'programacion',
        'python', 'matematicas', 'jugador', 'condicion',
        'reverso', 'agua', 'tablero', 'genios'
    ]

    palabra = random.choice(palabras)

    print("\nAdivina las letras")

    letras_usadas = ''
    intentos = 12

    while intentos > 0:

        fallos = 0

        for letra in palabra:
            if letra in letras_usadas:
                print(letra, end=" ")
            else:
                print("_", end=" ")
                fallos += 1

        print()

        if fallos == 0:
            print("¡Ganaste!")
            print("La palabra es:", palabra)
            break

        intento = input("Adivina una letra: ").lower()

        if len(intento) != 1:
            print("Por favor, introduce una sola letra.")
            continue

        if intento in letras_usadas:
            print("Ya habías probado esa letra.")
            continue

        letras_usadas += intento

        if intento not in palabra:
            intentos -= 1
            print("Incorrecto")
            print("Tienes", intentos, "intentos más")

            if intentos == 0:
                print("Perdiste")
                print("La palabra era:", palabra)
