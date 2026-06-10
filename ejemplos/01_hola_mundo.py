"""Módulo 01 — Fundamentos. Soluciones de referencia."""


def edad_aproximada() -> None:
    """Pide nombre y año de nacimiento y muestra la edad aproximada."""
    nombre = input("¿Cómo te llamas? ")
    anio = int(input("¿En qué año naciste? "))
    edad = 2026 - anio
    print(f"Hola {nombre}, tienes aproximadamente {edad} años.")


def area_circulo() -> None:
    """Calcula el área de un círculo a partir del radio."""
    radio = float(input("Radio del círculo: "))
    area = 3.1416 * radio ** 2
    print(f"El área es {area:.2f}")


def operaciones() -> None:
    """Pide dos números y muestra las operaciones básicas."""
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))
    print(f"Suma:           {a + b}")
    print(f"Resta:          {a - b}")
    print(f"Multiplicación: {a * b}")
    if b != 0:
        print(f"División:       {a / b}")
    else:
        print("División:       no se puede dividir entre cero")


if __name__ == "__main__":
    print("== Ejercicio 1 ==")
    edad_aproximada()
    print("\n== Ejercicio 2 ==")
    area_circulo()
    print("\n== Ejercicio 3 ==")
    operaciones()
