"""
Programa 1: Sistema de Gestión de Mascotas (Programación Tradicional)
Resuelve el registro y visualización de una mascota utilizando únicamente
variables y funciones, sin emplear clases ni objetos.
"""


def registrar_mascota():
    """
    Solicita los datos básicos de una mascota por teclado y los retorna.
    Valida que los campos de texto no estén vacíos y que la edad sea un número válido.
    """
    print("=== Registro de Mascota (Programación Tradicional) ===")

    # Solicitar y validar el nombre de la mascota
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    while not nombre:
        print("El nombre no puede estar vacío.")
        nombre = input("Ingrese el nombre de la mascota: ").strip()

    # Solicitar y validar la especie de la mascota
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato, Ave): ").strip()
    while not especie:
        print("La especie no puede estar vacía.")
        especie = input("Ingrese la especie de la mascota (ej. Perro, Gato, Ave): ").strip()

    # Solicitar y validar que la edad sea un número entero no negativo
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero para la edad.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """
    Muestra en consola la información registrada de la mascota de forma organizada.
    """
    unidad = "año" if edad == 1 else "años"
    print("\n--- Información de la Mascota ---")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} {unidad}")
    print("---------------------------------")


def main():
    """
    Función principal que coordina el flujo secuencial del programa.
    """
    # Llamada a la función de registro; los datos se almacenan en variables locales
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()

    # Llamada a la función de visualización pasando las variables como argumentos
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


# Punto de entrada del script
if __name__ == "__main__":
    main()