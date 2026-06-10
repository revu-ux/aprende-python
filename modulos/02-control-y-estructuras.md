# Módulo 02 — Control de flujo y estructuras de datos

> Objetivo: tomar decisiones, repetir tareas y organizar colecciones de datos.

---

## 1. Condicionales: `if` / `elif` / `else`

El programa decide qué hacer según una condición.

```python
edad = 18

if edad < 18:
    print("Menor de edad")
elif edad == 18:
    print("Justo 18")
else:
    print("Mayor de edad")
```

⚠️ **La indentación importa.** Python usa los espacios (4 por convención) para
saber qué líneas pertenecen a cada bloque. No hay llaves `{}`.

---

## 2. Bucles

### `for` — recorrer una secuencia

```python
for numero in [1, 2, 3]:
    print(numero)

# range genera secuencias de números
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 11, 2):  # 1, 3, 5, 7, 9 (inicio, fin, paso)
    print(i)
```

### `while` — repetir mientras se cumpla una condición

```python
contador = 0
while contador < 3:
    print(contador)
    contador += 1   # equivale a contador = contador + 1
```

### Controlar el bucle

```python
for i in range(10):
    if i == 5:
        break      # sale del bucle
    if i % 2 == 0:
        continue   # salta a la siguiente iteración
    print(i)       # 1, 3
```

---

## 3. Estructuras de datos

Aquí está el corazón de Python. Cuatro colecciones que debes dominar.

### Listas — colección ordenada y modificable

```python
frutas = ["manzana", "pera", "uva"]

frutas[0]            # "manzana"  (índice empieza en 0)
frutas[-1]           # "uva"      (índice negativo: desde el final)
frutas.append("kiwi")  # añade al final
frutas.remove("pera")  # elimina por valor
len(frutas)            # cantidad de elementos

# Rebanado (slicing)
numeros = [0, 1, 2, 3, 4, 5]
numeros[1:4]   # [1, 2, 3]
numeros[:3]    # [0, 1, 2]
numeros[::2]   # [0, 2, 4]
```

### Tuplas — colección ordenada e **inmutable**

```python
coordenada = (40.4, -3.7)   # no se puede modificar
lat, lon = coordenada       # desempaquetado
```

Úsalas cuando los datos no deban cambiar (coordenadas, registros fijos).

### Diccionarios — pares clave-valor

```python
persona = {
    "nombre": "Ana",
    "edad": 30,
    "ciudad": "Madrid"
}

persona["nombre"]            # "Ana"
persona["email"] = "a@x.com" # añadir o actualizar
persona.get("telefono", "?") # valor por defecto si no existe

for clave, valor in persona.items():
    print(f"{clave}: {valor}")
```

Los diccionarios son **la estructura más importante de Python**: están detrás de
los objetos, el JSON, las configuraciones y casi toda la web.

### Conjuntos (sets) — elementos únicos sin orden

```python
numeros = {1, 2, 2, 3, 3, 3}   # {1, 2, 3} (elimina duplicados)
a = {1, 2, 3}
b = {3, 4, 5}
a & b   # {3}        intersección
a | b   # {1,2,3,4,5} unión
```

---

## 4. Comprensiones de listas

Una forma compacta y *pythónica* de crear listas:

```python
# Tradicional
cuadrados = []
for n in range(5):
    cuadrados.append(n ** 2)

# Comprensión (equivalente, más limpio)
cuadrados = [n ** 2 for n in range(5)]   # [0, 1, 4, 9, 16]

# Con condición
pares = [n for n in range(10) if n % 2 == 0]   # [0, 2, 4, 6, 8]
```

Esta sintaxis es muy usada en datos e IA. Compáctala sin abusar: si la línea se
vuelve ilegible, vuelve al bucle tradicional.

---

## Ejercicios

1. Pide 5 números al usuario, guárdalos en una lista y muestra el mayor
   (`max()`) y el promedio.
2. Crea un diccionario con 3 países y su capital. Recórrelo e imprime
   "La capital de X es Y".
3. Usa una comprensión de lista para obtener los múltiplos de 3 entre 1 y 50.

➡️ Solución de referencia en [`ejemplos/02_estructuras.py`](../ejemplos/02_estructuras.py).

---

**Anterior:** [Módulo 01](01-fundamentos.md) · **Siguiente:** [Módulo 03 — Funciones y módulos](03-funciones-y-modulos.md)
