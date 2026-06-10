"""Módulo 04 — POO y manejo de errores. Soluciones de referencia."""

from dataclasses import dataclass


class CuentaBancaria:
    """Cuenta bancaria sencilla con depósito y retiro."""

    def __init__(self, titular: str, saldo: float = 0.0) -> None:
        self.titular = titular
        self.saldo = saldo

    def depositar(self, cantidad: float) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad a depositar debe ser positiva")
        self.saldo += cantidad

    def retirar(self, cantidad: float) -> None:
        if cantidad > self.saldo:
            raise ValueError("Fondos insuficientes")
        self.saldo -= cantidad

    def consultar_saldo(self) -> float:
        return self.saldo


@dataclass
class Punto:
    """Ejemplo de dataclass: una clase que solo guarda datos."""

    x: float
    y: float


def contar_lineas(ruta: str) -> int:
    """Cuenta las líneas de un archivo, manejando que no exista."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return len(f.readlines())
    except FileNotFoundError:
        print(f"El archivo '{ruta}' no existe.")
        return 0


if __name__ == "__main__":
    cuenta = CuentaBancaria("Ana", 100)
    cuenta.depositar(50)
    print("Saldo:", cuenta.consultar_saldo())   # 150
    try:
        cuenta.retirar(500)
    except ValueError as e:
        print("Error:", e)

    print(Punto(3.0, 4.0))                       # Punto(x=3.0, y=4.0)
    print("Líneas:", contar_lineas("no_existe.txt"))
