"""
Módulo mascota.py
Define la clase Mascota aplicando los principios de abstracción,
atributos y métodos de la Programación Orientada a Objetos (POO).
"""


class Mascota:
    """
    Representa una mascota con sus características básicas (atributos)
    y comportamientos principales (métodos).
    """

    def __init__(self, nombre, especie, edad):
        """
        Constructor de la clase Mascota.
        Inicializa los atributos de cada objeto creado a partir de esta clase.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """
        Muestra en consola la información organizada de la mascota.
        """
        unidad = "año" if self.edad == 1 else "años"
        print("--- Información de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} {unidad}")
        print("---------------------------------")

    def hacer_sonido(self):
        """
        Simula el sonido característico de la mascota según su especie.
        """
        sonidos = {
            "perro": "¡Guau, guau!",
            "gato": "¡Miau, miau!",
            "ave": "¡Pío, pío!",
            "pájaro": "¡Pío, pío!",
            "loro": "¡Hola! ¡Pío, pío!",
            "vaca": "¡Muuu!",
        }
        # Busca el sonido correspondiente en minúsculas o usa un mensaje genérico
        sonido = sonidos.get(self.especie.lower(), "emite un sonido característico.")
        print(f"{self.nombre} ({self.especie}) dice: {sonido}\n")