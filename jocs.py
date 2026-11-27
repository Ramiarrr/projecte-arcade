import random
import robot


def janken():
    print("\n--- PEDRA, PAPER, TISORA ---")
    print("1. El primer que arribi a 3 victòries")
    print("2. Al millor de 5 rondes")

    mode = input("Tria el mode (1/2): ")
    while mode != "1" and mode != "2":
        mode = input("Opció incorrecta. Tria 1 o 2: ")
    punts_jugador = 0
    punts_robot = 0
    rondes = 0

    while True:
        if mode == "1":
            if punts_jugador == 3 or punts_robot == 3:
                break
        else:
            if rondes == 5 or punts_jugador == 3 or punts_robot == 3:
                break

        jugada = input("Pedra, paper o tisora? ").lower()
        if jugada != "pedra" and jugada != "paper" and jugada != "tisora":
            print("Jugada no vàlida.")
            continue

        jugada_robot = robot.jugar()  # <-- canvia pel nom real de la funció
        print("El robot ha triat:", jugada_robot)
        rondes += 1

        if jugada == jugada_robot:
            print("Empat!")
        elif (jugada == "pedra" and jugada_robot == "tisora") or \
             (jugada == "paper" and jugada_robot == "pedra") or \
             (jugada == "tisora" and jugada_robot == "paper"):
            print("Has guanyat la ronda!")
            punts_jugador += 1
        else:
            print("El robot guanya la ronda.")
            punts_robot += 1

        print(f"Marcador: tu {punts_jugador} - robot {punts_robot}")

    if punts_jugador > punts_robot:
        print("Has guanyat la partida!")
    elif punts_robot > punts_jugador:
        print("El robot guanya la partida...")
    else:
        print("La partida acaba en empat.")

def nana():
    print("\n--- ENDEVINA EL NÚMERO ---")
    secret = random.randint(1, 100)
    intents = 0

    while True:
        try:
            numero = int(input("Introdueix un número (1-100): "))
        except ValueError:
            print("Has d'escriure un número.")
            continue
        intents += 1
        if numero > secret:
            print("Massa alt")
        elif numero < secret:
            print("Massa baix")
        else:
            print(f"Felicitats! L'has endevinat en {intents} intents.")
            break