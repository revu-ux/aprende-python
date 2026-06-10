"""Módulo 07 — PYME: costos, contabilidad y tributación. Ejemplo de referencia.

Modela una pequeña empresa y calcula costos, punto de equilibrio, estado de
resultados, impuesto a la renta e IVA a pagar.

Usa solo la biblioteca estándar (dataclasses). Las tasas son PARÁMETROS:
nunca se dejan fijas, porque cambian por país y por año.

AVISO: material educativo de programación, no asesoría contable ni tributaria.
"""

from dataclasses import dataclass, field


@dataclass
class Producto:
    """Un producto con su precio de venta y sus costos por unidad."""

    nombre: str
    precio_venta: float          # precio neto, sin IVA
    costo_variable: float        # materia prima, comisiones, etc.

    def margen_contribucion(self) -> float:
        """Cuánto aporta cada unidad a cubrir los costos fijos."""
        return self.precio_venta - self.costo_variable

    def precio_con_iva(self, tasa_iva: float) -> float:
        """Precio final que paga el cliente."""
        return self.precio_venta * (1 + tasa_iva)


@dataclass
class PYME:
    """Una PYME con sus costos fijos, gastos y tasas tributarias."""

    nombre: str
    costos_fijos: float                 # alquiler, sueldos base (mensual)
    tasa_iva: float = 0.21              # configurable por país
    tasa_renta: float = 0.25           # impuesto sobre la utilidad
    productos: list[Producto] = field(default_factory=list)

    def punto_equilibrio(self, producto: Producto) -> float:
        """Unidades a vender para no ganar ni perder."""
        margen = producto.margen_contribucion()
        if margen <= 0:
            raise ValueError(
                "El precio no cubre el costo variable: no hay punto de equilibrio."
            )
        return self.costos_fijos / margen

    def estado_resultados(
        self, ingresos: float, costos: float, gastos: float
    ) -> dict[str, float]:
        """Estado de resultados simplificado con impuesto a la renta."""
        utilidad_antes = ingresos - costos - gastos
        impuesto = max(utilidad_antes, 0) * self.tasa_renta
        utilidad_neta = utilidad_antes - impuesto
        return {
            "ingresos": ingresos,
            "costos": costos,
            "gastos": gastos,
            "utilidad_antes_impuestos": utilidad_antes,
            "impuesto_renta": impuesto,
            "utilidad_neta": utilidad_neta,
        }

    def iva_a_pagar(self, ventas_netas: float, compras_netas: float) -> float:
        """IVA a declarar = débito fiscal (ventas) - crédito fiscal (compras)."""
        debito = ventas_netas * self.tasa_iva
        credito = compras_netas * self.tasa_iva
        return debito - credito


def _moneda(valor: float) -> str:
    """Formatea un número como importe con separador de miles."""
    return f"$ {valor:,.2f}"


if __name__ == "__main__":
    # --- Definimos la empresa y un producto ---
    silla = Producto(nombre="Silla", precio_venta=50_000, costo_variable=30_000)
    empresa = PYME(
        nombre="Muebles del Sur",
        costos_fijos=2_000_000,   # costos fijos mensuales
        tasa_iva=0.21,
        tasa_renta=0.25,
        productos=[silla],
    )

    print(f"=== {empresa.nombre} ===\n")

    # 1. Costos y precio con IVA
    print("1) Producto:", silla.nombre)
    print("   Margen de contribución:", _moneda(silla.margen_contribucion()))
    print("   Precio con IVA:", _moneda(silla.precio_con_iva(empresa.tasa_iva)))

    # 2. Punto de equilibrio
    unidades = empresa.punto_equilibrio(silla)
    print(f"\n2) Punto de equilibrio: {unidades:.0f} unidades/mes")

    # 3 y 4. Estado de resultados con impuesto a la renta
    print("\n3-4) Estado de resultados del mes:")
    resultado = empresa.estado_resultados(
        ingresos=8_000_000, costos=4_800_000, gastos=2_000_000
    )
    for concepto, valor in resultado.items():
        print(f"     {concepto:28s} {_moneda(valor)}")

    # 5. IVA a pagar
    iva = empresa.iva_a_pagar(ventas_netas=8_000_000, compras_netas=4_800_000)
    print(f"\n5) IVA a declarar este mes: {_moneda(iva)}")

    print(
        "\nAVISO: cálculo educativo. Valida tasas y reglas con la normativa "
        "tributaria vigente de tu país y con un profesional."
    )
