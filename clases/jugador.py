import random

class Jugador:
    def __init__ (self, nombre):
        self.nombre = nombre
        self.salud = 100
        self.nivel = 1
        self.experiencia = 0

    def atacar (self):
        return random.randint(10, 20) * self.nivel 

    def recibir_dano (self, dano):
        self.salud -= dano
        if self.salud <= 0:
            print(f"{self.nombre} ha sido derrotado.")
        else:
            print (f"{self.nombre} tiene {self.salud} puntos de salud restantes.")      

    def ganar_experiencia (self, puntos):
        print (f"{self.nombre} ha ganado {puntos} puntos de experiencia.")
        self.experiencia += puntos
        if self.experiencia >= 100:
            self.nivel += 1
            self.experiencia = 0
            print(f"{self.nombre} ha subido al nivel {self.nivel}!")