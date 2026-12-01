class Producto:
    """Representa un producto dentro de un inventario comercial."""

    def __init__(self, nombre: str, categoria: str, precio: float, stock: int):
        self.nombre = nombre
        self.categoria = categoria
        self.__precio = precio  # Atributo privado (encapsulación)
        self.stock = stock

    def mostrar_informacion(self) -> None:
        """Muestra en consola los detalles actuales del producto."""
        print(f"Producto: {self.nombre}")
        print(f"Categoría: {self.categoria}")
        print(f"Precio: ${self.__precio:.2f}")
        print(f"Stock disponible: {self.stock} unidades")
        print("-" * 35)

    def aplicar_descuento(self, porcentaje: float) -> None:
        """Reduce el precio del producto según un porcentaje válido (0-100)."""
        if 0 < porcentaje < 100:
            descuento = self.__precio * (porcentaje / 100)
            self.__precio -= descuento
            print(
                f"Descuento del {porcentaje}% aplicado a '{self.nombre}'. "
                f"Nuevo precio: ${self.__precio:.2f}"
            )
        else:
            print("Error: el porcentaje de descuento debe estar entre 1 y 99.")

    def vender(self, cantidad: int) -> None:
        """Descuenta unidades del stock si hay disponibilidad suficiente."""
        if cantidad <= 0:
            print("Error: la cantidad a vender debe ser mayor a cero.")
        elif cantidad <= self.stock:
            self.stock -= cantidad
            total = self.__precio * cantidad
            print(
                f"Venta realizada: {cantidad} unidad(es) de '{self.nombre}'. "
                f"Total: ${total:.2f} | Stock restante: {self.stock}"
            )
        else:
            print(
                f"Stock insuficiente para '{self.nombre}'. "
                f"Disponible: {self.stock}, solicitado: {cantidad}."
            )


if __name__ == "__main__":
    # Creación de dos objetos distintos a partir de la clase Producto
    laptop = Producto("Laptop Dell XPS 13", "Computación", 1250.00, 10)
    audifonos = Producto("Audífonos Sony WH-1000XM5", "Audio", 350.00, 25)

    # Estado inicial de los objetos
    print("=== INVENTARIO INICIAL ===")
    laptop.mostrar_informacion()
    audifonos.mostrar_informacion()

    # Uso de métodos en ambos objetos
    print("=== OPERACIONES ===")
    laptop.aplicar_descuento(10)
    laptop.vender(2)

    audifonos.aplicar_descuento(15)
    audifonos.vender(5)

    # Estado final actualizado
    print("\n=== INVENTARIO ACTUALIZADO ===")
    laptop.mostrar_informacion()
    audifonos.mostrar_informacion()