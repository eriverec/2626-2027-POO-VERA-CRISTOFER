"""
Programa 2: Sistema de Gestión de Mascotas (Programación Orientada a Objetos)
Archivo principal encargado de instanciar objetos de la clase Mascota
y ejecutar sus métodos.
"""

from mascota import Mascota


def main():
    """
    Función principal que crea múltiples instancias de Mascota
    y ejecuta sus métodos para mostrar sus datos y comportamientos.
    """
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de objetos (instancias) de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)
    mascota_3 = Mascota("Kiwi", "Loro", 1)

    # Lista para gestionar los objetos de manera ordenada
    mascotas = [mascota_1, mascota_2, mascota_3]

    # Ejecución de los métodos definidos en cada objeto
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


# Punto de entrada del script
if __name__ == "__main__":
    main()