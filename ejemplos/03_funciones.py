"""Módulo 03 — Funciones y módulos. Soluciones de referencia."""

import random


def es_primo(n: int) -> bool:
    """Indica si n es un número primo."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


def celsius_a_fahrenheit(c: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    return c * 9 / 5 + 32


def fahrenheit_a_celsius(f: float) -> float:
    """Convierte grados Fahrenheit a Celsius."""
    return (f - 32) * 5 / 9


def juego_adivinar() -> None:
    """Juego: adivinar un número entre 1 y 100."""
    secreto = random.randint(1, 100)
    intentos = 0
    print("Adivina el número entre 1 y 100.")
    while True:
        intento = int(input("Tu número: "))
        intentos += 1
        if intento < secreto:
            print("Más alto.")
        elif intento > secreto:
            print("Más bajo.")
        else:
            print(f"¡Correcto! Lo lograste en {intentos} intentos.")
            break


if __name__ == "__main__":
    print("¿Es 7 primo?", es_primo(7))
    print("25 °C =", celsius_a_fahrenheit(25), "°F")
    print("77 °F =", fahrenheit_a_celsius(77), "°C")
    juego_adivinar()
