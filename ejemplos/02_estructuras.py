"""Módulo 02 — Control y estructuras de datos. Soluciones de referencia."""


def estadisticas_numeros() -> None:
    """Pide 5 números y muestra el mayor y el promedio."""
    numeros: list[float] = []
    for i in range(5):
        n = float(input(f"Número {i + 1}: "))
        numeros.append(n)
    print(f"Mayor:    {max(numeros)}")
    print(f"Promedio: {sum(numeros) / len(numeros):.2f}")


def capitales() -> None:
    """Recorre un diccionario de países y sus capitales."""
    capitales = {
        "España": "Madrid",
        "Francia": "París",
        "Japón": "Tokio",
    }
    for pais, capital in capitales.items():
        print(f"La capital de {pais} es {capital}")


def multiplos_de_tres() -> list[int]:
    """Devuelve los múltiplos de 3 entre 1 y 50 usando comprensión de lista."""
    return [n for n in range(1, 51) if n % 3 == 0]


if __name__ == "__main__":
    print("== Ejercicio 1 ==")
    estadisticas_numeros()
    print("\n== Ejercicio 2 ==")
    capitales()
    print("\n== Ejercicio 3 ==")
    print(multiplos_de_tres())
