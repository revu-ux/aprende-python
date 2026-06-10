# Módulo 03 — Funciones y módulos

> Objetivo: dejar de repetir código y empezar a organizar programas reales.

---

## 1. ¿Qué es una función?

Un bloque de código con nombre que ejecutas cuando lo necesitas. Evita repetir y
hace el código legible.

```python
def saludar(nombre):
    return f"Hola, {nombre}"

mensaje = saludar("Ana")
print(mensaje)   # Hola, Ana
```

- `def` define la función.
- `nombre` es un **parámetro** (la entrada).
- `return` devuelve un resultado. Sin `return`, la función devuelve `None`.

---

## 2. Parámetros

```python
# Valores por defecto
def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"

saludar("Ana")              # Hola, Ana
saludar("Ana", "Buenas")    # Buenas, Ana

# Argumentos por nombre (keyword arguments)
saludar(saludo="Hey", nombre="Leo")

# Número variable de argumentos
def sumar(*numeros):
    return sum(numeros)

sumar(1, 2, 3, 4)   # 10
```

---

## 3. Docstrings y *type hints*

La forma moderna de escribir funciones documenta los tipos y el propósito:

```python
def area_rectangulo(base: float, altura: float) -> float:
    """Calcula el área de un rectángulo.

    Args:
        base: longitud de la base.
        altura: longitud de la altura.

    Returns:
        El área (base * altura).
    """
    return base * altura
```

Los **type hints** (`base: float`, `-> float`) no obligan a Python pero:

- Documentan qué espera y devuelve la función.
- Permiten que editores y herramientas como `mypy` detecten errores **antes** de ejecutar.
- Son la base sobre la que la **IA asistente entiende tu código** (lo veremos en el Módulo 05).

Hoy son prácticamente obligatorios en proyectos profesionales.

---

## 4. Ámbito (scope) de variables

```python
x = 10              # variable global

def f():
    y = 5           # variable local: solo existe dentro de f()
    return x + y    # puede leer la global

f()    # 15
# print(y) -> Error: y no existe fuera de la función
```

Regla práctica: evita las variables globales. Pasa los datos como **parámetros**
y devuélvelos con **return**.

---

## 5. Módulos: reutilizar código entre archivos

Un **módulo** es simplemente un archivo `.py`. Puedes importar su contenido.

```python
# archivo: matematicas.py
def cuadrado(n):
    return n ** 2

PI = 3.14159
```

```python
# archivo: main.py
import matematicas

print(matematicas.cuadrado(4))   # 16
print(matematicas.PI)            # 3.14159

# o importar solo lo que necesitas
from matematicas import cuadrado
print(cuadrado(5))               # 25
```

### La biblioteca estándar

Python viene "con pilas incluidas": miles de funciones listas para usar.

```python
import math
math.sqrt(16)      # 4.0
math.pi            # 3.141592...

import random
random.randint(1, 6)        # dado: número aleatorio 1-6
random.choice(["a", "b"])   # elige un elemento al azar

import datetime
datetime.date.today()       # fecha de hoy
```

### Paquetes externos: `pip`

Lo que no está en la biblioteca estándar se instala con `pip`:

```bash
pip install requests       # peticiones HTTP
pip install pandas         # análisis de datos
```

Estos paquetes viven en [PyPI](https://pypi.org), el repositorio público con
más de 500.000 librerías. Es una de las grandes razones del dominio de Python.

---

## 6. El bloque `if __name__ == "__main__"`

```python
def main():
    print("Programa ejecutándose")

if __name__ == "__main__":
    main()
```

Esto hace que `main()` se ejecute **solo si corres el archivo directamente**, no
cuando lo importas como módulo. Es una convención estándar que verás en todas partes.

---

## Ejercicios

1. Escribe una función `es_primo(n)` que devuelva `True` o `False`.
2. Crea un módulo `conversor.py` con funciones para pasar de celsius a fahrenheit
   y viceversa. Impórtalo desde otro archivo.
3. Usa `random` para crear un juego que genere un número 1-100 y el usuario lo adivine.

➡️ Solución de referencia en [`ejemplos/03_funciones.py`](../ejemplos/03_funciones.py).

---

**Anterior:** [Módulo 02](02-control-y-estructuras.md) · **Siguiente:** [Módulo 04 — POO y manejo de errores](04-poo-y-errores.md)
