# Módulo 01 — Fundamentos de Python

> Objetivo: escribir tu primer programa y entender cómo Python guarda y manipula
> datos.

---

## 1. ¿Qué es Python?

Python es un lenguaje **interpretado**, de **alto nivel** y **tipado dinámico**.
En la práctica eso significa:

- **Interpretado:** ejecutas el código directamente, sin compilar antes.
- **Alto nivel:** la sintaxis se parece al inglés; te abstrae de la memoria y el hardware.
- **Tipado dinámico:** no declaras el tipo de las variables, Python lo deduce.

Su filosofía cabe en una frase: **"código legible es mejor que código astuto"**.
Escribe `import this` en un intérprete de Python para leer el *Zen de Python*.

---

## 2. Tu primer programa

```python
print("¡Hola, mundo!")
```

`print()` es una **función**: muestra texto en pantalla. Todo lo que va entre
comillas es una **cadena de texto** (string).

---

## 3. Variables y tipos básicos

Una variable es un **nombre** que apunta a un valor.

```python
nombre = "Ana"        # str  -> texto
edad = 30             # int  -> número entero
altura = 1.68         # float -> número decimal
es_programadora = True # bool -> verdadero / falso
```

No se declara el tipo: Python lo infiere. Puedes comprobarlo:

```python
print(type(edad))    # <class 'int'>
print(type(altura))  # <class 'float'>
```

### Los cuatro tipos que usarás todo el tiempo

| Tipo | Ejemplo | Para qué sirve |
|------|---------|----------------|
| `str` | `"hola"` | Texto |
| `int` | `42` | Enteros |
| `float` | `3.14` | Decimales |
| `bool` | `True` / `False` | Lógica |

---

## 4. Operadores

### Aritméticos

```python
7 + 2   # 9   suma
7 - 2   # 5   resta
7 * 2   # 14  multiplicación
7 / 2   # 3.5 división (siempre float)
7 // 2  # 3   división entera
7 % 2   # 1   resto (módulo)
7 ** 2  # 49  potencia
```

### Comparación (devuelven `True` o `False`)

```python
5 == 5   # True   igualdad
5 != 3   # True   distinto
5 > 3    # True
5 <= 5   # True
```

### Lógicos

```python
True and False  # False
True or False   # True
not True        # False
```

---

## 5. Trabajar con texto

```python
nombre = "Ana"
saludo = "Hola, " + nombre        # concatenación
print(saludo)                     # Hola, Ana

# f-strings: la forma moderna y recomendada (Python 3.6+)
edad = 30
print(f"{nombre} tiene {edad} años")   # Ana tiene 30 años

# Métodos útiles
print(nombre.upper())    # ANA
print(nombre.lower())    # ana
print(len(nombre))       # 3  (longitud)
```

Las **f-strings** son hoy el estándar: rápidas, legibles y permiten meter
expresiones directamente entre llaves `{}`.

---

## 6. Entrada del usuario

```python
nombre = input("¿Cómo te llamas? ")
print(f"Encantado, {nombre}")

# input() siempre devuelve texto: convierte si necesitas números
edad = int(input("¿Cuántos años tienes? "))
print(f"El año que viene tendrás {edad + 1}")
```

---

## 7. Comentarios

```python
# Esto es un comentario de una línea

"""
Esto es un comentario
de varias líneas (docstring).
"""
```

Comenta el **porqué**, no el **qué**. El buen código ya dice qué hace.

---

## Ejercicios

1. Crea un programa que pida tu nombre y tu año de nacimiento, y muestre tu edad
   aproximada.
2. Calcula el área de un círculo pidiendo el radio (`area = 3.1416 * radio ** 2`).
3. Pide dos números y muestra su suma, resta, multiplicación y división.

➡️ Solución de referencia en [`ejemplos/01_hola_mundo.py`](../ejemplos/01_hola_mundo.py).

---

**Siguiente:** [Módulo 02 — Control y estructuras de datos](02-control-y-estructuras.md)
