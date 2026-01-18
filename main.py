from clases.jugador import Jugador
from clases.enemigo import Enemigo
import random


def main():
    enemigo_derrotado = []

    nombre_jugador = input(
        "Bienvenido al mundo Game! Ingrese el nombre de su jugador: "
    )
    jugador = Jugador(nombre_jugador)

    enemigo = [Enemigo("Goblin", 50, 10), Enemigo("Orco", 80, 15)]
    print("¡Comienza la aventura!")

    while enemigo:
        enemigo_actual = random.choice(enemigo)
        if enemigo_actual in enemigo_derrotado:
            continue

        print(
            f"Te has encontrado con un {enemigo_actual.nombre}!  Prepárate para la batalla."
        )

        while enemigo_actual.salud > 0:
            accion = input("¿Qué deseas hacer? (atacar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(
                    f"{jugador.nombre} ataca al {enemigo_actual.nombre} causando {dano_jugador} de daño."
                )
                enemigo_actual.recibir_dano(dano_jugador)

                dano_enemigo = enemigo_actual.atacar()
                print(
                    f"{enemigo_actual.nombre} ataca a {jugador.nombre} causando {dano_enemigo} de daño."
                )
                jugador.recibir_dano(dano_enemigo)

            elif accion == "huir":
                print(f"{jugador.nombre} ha huido de la batalla.")
                break
        if jugador.salud <= 0:
            print("¡Has perdido, juego terminado!")
            break

        if enemigo_actual.salud <= 0:
            enemigo_derrotado.append(enemigo_actual)
            enemigo.remove(enemigo_actual)
            print(f"{jugador.nombre} ha derrotado al {enemigo_actual.nombre}!")

        jugador.ganar_experiencia(20)

        continuar = input("¿Deseas continuar la aventura? (si/no): ").lower()
        if continuar != "si":
            print("¡Gracias por jugar! Hasta la próxima aventura.")
            break
    if not enemigo:
        print("¡Felicidades! Has derrotado a todos los enemigos.")        

if __name__ == "__main__":
    main()
