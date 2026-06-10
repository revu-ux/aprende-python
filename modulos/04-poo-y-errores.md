# Módulo 04 — Programación orientada a objetos y errores

> Objetivo: modelar el mundo con clases y escribir programas que no se rompan.

---

## 1. ¿Por qué objetos?

Hasta ahora separabas **datos** (variables) de **comportamiento** (funciones). La
programación orientada a objetos (POO) los une en una sola entidad: el **objeto**.

Una **clase** es el molde; un **objeto** es la pieza fabricada con ese molde.

```python
class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre      # atributo
        self.edad = edad

    def ladrar(self):             # método
        return f"{self.nombre} dice ¡Guau!"

# Crear objetos (instancias)
firulais = Perro("Firulais", 3)
print(firulais.nombre)       # Firulais
print(firulais.ladrar())     # Firulais dice ¡Guau!
```

- `__init__` es el **constructor**: se ejecuta al crear el objeto.
- `self` se refiere al propio objeto. Siempre es el primer parámetro de los métodos.
- Los **atributos** guardan datos; los **métodos** son funciones del objeto.

---

## 2. Herencia: reutilizar y especializar

```python
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def describir(self):
        return f"Soy {self.nombre}"

class Gato(Animal):                 # Gato hereda de Animal
    def maullar(self):
        return "Miau"

michi = Gato("Michi")
print(michi.describir())   # Soy Michi  (heredado)
print(michi.maullar())     # Miau       (propio)
```

La herencia permite crear jerarquías sin repetir código.

---

## 3. Dataclasses: la forma moderna

Desde Python 3.7, para clases que solo guardan datos hay una forma mucho más limpia:

```python
from dataclasses import dataclass

@dataclass
class Punto:
    x: float
    y: float

p = Punto(3.0, 4.0)
print(p)        # Punto(x=3.0, y=4.0)  ¡representación automática!
print(p.x)      # 3.0
```

`@dataclass` genera por ti el constructor, la comparación y la impresión.
Muy usada en código moderno y en proyectos de datos/IA.

---

## 4. Manejo de errores: `try` / `except`

Los programas reales fallan: un archivo no existe, el usuario escribe texto donde
esperabas un número, la red se cae. No dejes que el programa explote.

```python
try:
    edad = int(input("Tu edad: "))
    resultado = 100 / edad
except ValueError:
    print("Eso no es un número válido")
except ZeroDivisionError:
    print("La edad no puede ser cero")
else:
    print(f"Resultado: {resultado}")   # solo si no hubo error
finally:
    print("Fin")                       # se ejecuta siempre
```

### Lanzar tus propios errores

```python
def retirar(saldo, cantidad):
    if cantidad > saldo:
        raise ValueError("Fondos insuficientes")
    return saldo - cantidad
```

Regla de oro: **captura solo los errores que sabes manejar**. No uses un
`except:` vacío que oculte todos los problemas.

---

## 5. Trabajar con archivos

```python
# Escribir (with cierra el archivo automáticamente)
with open("notas.txt", "w", encoding="utf-8") as f:
    f.write("Primera línea\n")

# Leer
with open("notas.txt", "r", encoding="utf-8") as f:
    contenido = f.read()
    print(contenido)
```

El bloque `with` (context manager) garantiza que el archivo se cierre aunque
ocurra un error. Es la forma correcta y moderna de manejar recursos.

---

## Ejercicios

1. Crea una clase `CuentaBancaria` con métodos `depositar`, `retirar` y
   `consultar_saldo`. Lanza un error si se intenta retirar de más.
2. Convierte una clase de datos simple en una `@dataclass`.
3. Escribe un programa que lea un archivo y cuente cuántas líneas tiene,
   manejando el caso de que el archivo no exista (`FileNotFoundError`).

➡️ Solución de referencia en [`ejemplos/04_poo.py`](../ejemplos/04_poo.py).

---

**Anterior:** [Módulo 03](03-funciones-y-modulos.md) · **Siguiente:** [Módulo 05 — Python en la actualidad](05-python-en-la-actualidad.md)
