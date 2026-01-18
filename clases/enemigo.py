import random

class Enemigo:
    def __init__(self, nombre, salud, ataque):
        self.nombre = nombre
        self.salud = salud
        self.ataque = ataque

    def atacar(self):
        return random.randint(5, 15)

    def recibir_dano(self, dano):
        self.salud -= dano
        if self.salud <= 0:
            print(f"{self.nombre} ha sido derrotado.")
            return True
        return False
    
    

