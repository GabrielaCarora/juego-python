import random

from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input(
        "¡Bienvenido a la aventura en el Espacio! Por favor, ingresa tu nombre: "
    )
    jugador = Jugador(nombre_jugador)

    enemigos = [
        Enemigo("Torrente", 50, 10),
        Enemigo("Meduza", 30, 5),
        Enemigo("Leona", 70, 15),
    ]

    enemigos_derrotados = []

    print("¡Comienza la aventura!")

    while enemigos:
        enemigo_actual = random.choice(enemigos)

        print(f"Tu enemigo es {enemigo_actual.nombre}")

        while enemigo_actual.salud > 0:
            accion = input("¿Que deseas hacer? (atacar/huir)").lower()

            if accion == "atacar":
                dano_del_jugador = jugador.atacar()
                print(f"Has atacado a {enemigo_actual.nombre} y le has causado {dano_del_jugador} de daño")
                enemigo_actual.recibir_dano(dano_del_jugador)
            
                if enemigo_actual.salud > 0:
                    dano_del_enemigo = enemigo_actual.atacar()
                    print(f"{enemigo_actual.nombre} te atacó y te hizo {dano_del_enemigo} de daño")
                    jugador.recibir_dano(dano_del_enemigo)

                    if jugador.salud <= 0:
                        break

            elif accion == "huir":
                print(f"{jugador.nombre}, Has decidio Huir")
                break

        if jugador.salud <= 0:
            print("¡Has perdido la partida!")
            break

        if enemigo_actual.salud <=0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)
            jugador.ganar_experiencia(20)
        
        continuar = input("¿Quieres continuar la partida? (s/n): ").lower()

        if continuar != "s":
            print("¡Gracias por haber jugado!")
            break
if __name__ == "__main__":
    main()


