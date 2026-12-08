# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Cristofer Eri Vera Iturralde 
**Asignatura:** Programación Orientada a Objetos  

---

## Descripción del Proyecto

Este repositorio contiene dos soluciones en Python para un sistema básico de gestión de mascotas, desarrolladas bajo dos paradigmas distintos con el objetivo de comparar su estructura, organización y escalabilidad.

### Estructura del Repositorio

```text
.
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)
Resuelve el problema de forma secuencial y procedural utilizando únicamente variables y funciones, sin clases ni objetos:
- `registrar_mascota()`: solicita y valida por teclado el nombre, la especie y la edad de la mascota.
- `mostrar_informacion(nombre, especie, edad)`: imprime los datos registrados de manera estructurada.
- `main()`: coordina la ejecución del flujo principal.

**Ejecución:**
```bash
python programacion_tradicional/tradicional.py
```

### 2. Programación Orientada a Objetos (`programacion_poo/`)
Separa el modelo de datos de la lógica de ejecución en dos archivos:
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: importa la clase `Mascota`, crea tres objetos (`Max`, `Luna` y `Kiwi`) y ejecuta los métodos correspondientes para cada instancia.

**Ejecución:**
```bash
python programacion_poo/main.py
```

---

## Reflexión: Programación Tradicional vs. Programación Orientada a Objetos

Al implementar el mismo sistema con ambos enfoques, se observan diferencias claras en la forma de estructurar y mantener el código:

1. **Organización de los datos y el comportamiento:** En la programación tradicional, los datos (`nombre`, `especie`, `edad`) existen en variables independientes que deben pasarse explícitamente como parámetros entre funciones. En la POO, los datos (atributos) y las acciones que operan sobre ellos (métodos) viven agrupados dentro de la clase `Mascota`, lo que reduce la dispersión del código.
2. **Abstracción y cercanía al problema real:** La POO permite modelar entidades del mundo real de forma directa. Pensar en una `Mascota` que *tiene* un nombre y *puede* hacer un sonido resulta más intuitivo que coordinar variables sueltas y funciones externas.
3. **Escalabilidad y reutilización:** Para manejar una sola mascota, el enfoque tradicional es rápido y directo. Sin embargo, al necesitar múltiples mascotas (como en `main.py`), la POO escala con mucha mayor limpieza: basta con instanciar nuevos objetos a partir de la misma clase sin duplicar lógica ni gestionar múltiples listas paralelas de variables.
4. **Modularidad y mantenimiento:** Separar la definición de la clase (`mascota.py`) del archivo ejecutable (`main.py`) facilita modificar o ampliar el comportamiento de las mascotas (por ejemplo, agregar un nuevo atributo o método) sin alterar la estructura general del programa principal.
