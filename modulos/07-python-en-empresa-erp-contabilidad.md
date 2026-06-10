# Módulo 07 — Python aplicado a la empresa: ERP, contabilidad, costos y tributación

> Objetivo: ver cómo lo aprendido se aplica a un caso real de negocio —la gestión
> de una **PYME**— usando Python para **contabilidad**, **estudio de costos** y
> **cálculo tributario**, y entender el papel de los **sistemas ERP**.

Este módulo une la programación con la gestión empresarial: el terreno donde
Python aporta más valor inmediato a una pequeña o mediana empresa.

---

## 1. ¿Qué es un ERP y por qué le importa a una PYME?

Un **ERP** (Enterprise Resource Planning, "planificación de recursos
empresariales") es un sistema que **integra en un solo lugar** todos los procesos
de una empresa:

```
        ┌──────────────── ERP ────────────────┐
        │                                       │
  Ventas / CRM   Compras   Inventario   Contabilidad
        │           │          │            │
        └───────── base de datos común ──────┘
                         │
              Costos · Tributos · Nómina · Reportes
```

En lugar de tener la contabilidad en una hoja de cálculo, el inventario en otra y
las facturas en papel, el ERP **comparte una sola fuente de datos**. Eso evita
errores, duplicidades y descuadres.

### ERP y PYMES

| Tipo | Ejemplos | Nota |
|------|----------|------|
| ERP de código abierto | **Odoo**, **ERPNext**, **Tryton** | Escritos en **Python**; ideales para PYMES |
| ERP comerciales | SAP Business One, Microsoft Dynamics | Más caros, orientados a empresas grandes |
| "ERP casero" | Python + base de datos | Para necesidades muy específicas |

> Dato clave: **Odoo, ERPNext y Tryton están escritos en Python.** Aprender
> Python te abre la puerta a personalizar el ERP que muchas PYMES ya usan.

---

## 2. Conceptos contables mínimos para programar

Para automatizar contabilidad no necesitas ser contador, pero sí entender la base.

### La ecuación contable

```
ACTIVO = PASIVO + PATRIMONIO
(lo que tengo) = (lo que debo) + (lo que es mío)
```

### Partida doble

Todo movimiento se registra **dos veces**: en el **debe** y en el **haber**, y
ambos lados deben sumar lo mismo. Es la regla que mantiene la contabilidad
cuadrada.

| Cuenta | Debe | Haber |
|--------|------|-------|
| Caja | 1.000 | |
| Ventas | | 1.000 |

### Conceptos que modelaremos en código

- **Ingreso:** dinero que entra por ventas.
- **Costo:** lo que cuesta producir/comprar lo que vendes.
- **Gasto:** lo que cuesta operar (alquiler, sueldos, servicios).
- **Margen / utilidad:** ingreso − costos − gastos.

---

## 3. Estudio de costos para PYMES

Saber cuánto cuesta realmente un producto es lo que decide si una PYME gana o
pierde dinero. Distinguimos:

| Tipo de costo | Definición | Ejemplo |
|---------------|------------|---------|
| **Costo fijo** | No cambia con la producción | Alquiler, sueldos base |
| **Costo variable** | Cambia con cada unidad | Materia prima, comisiones |
| **Costo total** | Fijos + variables | |

### Punto de equilibrio (break-even)

Es la cantidad de unidades que debes vender para **no perder ni ganar**:

```
Punto de equilibrio (unidades) =  Costos fijos
                                 ─────────────────────────────
                                 Precio − Costo variable unitario
```

Por debajo, la empresa pierde; por encima, gana. Lo calcularemos en Python en el
ejemplo del módulo.

### Margen de contribución

```
Margen de contribución = Precio de venta − Costo variable unitario
```

Es cuánto aporta cada unidad vendida a cubrir los costos fijos.

---

## 4. Cálculo tributario

Los impuestos varían **según el país**, pero la lógica de cálculo es la misma y se
automatiza muy bien con Python. Los más comunes para una PYME:

### IVA (Impuesto al Valor Agregado)

Se suma al precio de venta. El precio final lo paga el cliente; la empresa solo
**recauda y declara la diferencia** entre el IVA que cobra (débito fiscal) y el
que paga a sus proveedores (crédito fiscal).

```
Precio con IVA = Precio neto × (1 + tasa_IVA)
IVA a pagar    = IVA cobrado en ventas − IVA pagado en compras
```

> Las tasas cambian por país (p. ej. 21 % en España y Argentina, 19 % en Chile,
> 16 % en México). En código se deja como **parámetro configurable**, nunca fijo.

### Impuesto a la renta / utilidades

Se aplica un porcentaje sobre la **utilidad** (no sobre las ventas):

```
Impuesto a la renta = Utilidad antes de impuestos × tasa
Utilidad neta       = Utilidad antes de impuestos − impuesto
```

### Retenciones y regímenes simplificados

Muchos países tienen regímenes especiales para PYMES (monotributo, régimen
simplificado, etc.) con cálculos por tramos. Se modelan perfectamente con
condicionales (`if/elif`) o tablas de tramos, como verás en el ejemplo.

---

## 5. Por qué Python es ideal para esto

- **`pandas`**: lee y procesa libros contables y planillas de Excel/CSV en segundos.
- **`openpyxl`**: genera reportes en Excel listos para el contador.
- **Reglas claras como código**: las tasas y tramos tributarios se vuelven
  parámetros versionados, auditables y fáciles de actualizar cada año.
- **Integración con ERP**: Odoo/ERPNext exponen APIs en Python; puedes
  automatizar facturas, asientos y reportes.

```python
# Leer un libro de ventas y sumar el IVA, en pocas líneas
import pandas as pd

ventas = pd.read_csv("ventas.csv")          # columnas: fecha, neto
ventas["iva"] = ventas["neto"] * 0.21
ventas["total"] = ventas["neto"] + ventas["iva"]
print("IVA total a declarar:", ventas["iva"].sum())
```

---

## 6. Caso práctico integrado

El ejemplo [`ejemplos/07_pyme_costos_tributos.py`](../ejemplos/07_pyme_costos_tributos.py)
modela una PYME completa con clases (`@dataclass`) y calcula:

1. Costo total y precio con IVA de un producto.
2. **Punto de equilibrio** y margen de contribución.
3. Estado de resultados simplificado: ingresos − costos − gastos.
4. **Impuesto a la renta** y utilidad neta.
5. **IVA a pagar** (débito − crédito fiscal).

Reúne todo lo aprendido: variables, funciones, type hints, dataclasses y manejo
de números, aplicado a un problema real de negocio.

---

## Ejercicios

1. Modifica el ejemplo para que la **tasa de IVA y la de renta** se pidan al
   usuario (recuerda: nunca dejes las tasas fijas en el código).
2. Crea una función `punto_equilibrio(costos_fijos, precio, costo_variable)` y
   prueba qué pasa si el precio es igual al costo variable (¿qué error deberías
   manejar?).
3. Usando `pandas`, lee un CSV de ventas y calcula el IVA total del mes.
4. Investiga el régimen tributario para PYMES de tu país y escribe una función que
   calcule el impuesto por **tramos**.

➡️ Solución de referencia en [`ejemplos/07_pyme_costos_tributos.py`](../ejemplos/07_pyme_costos_tributos.py).

---

## Para seguir aprendiendo

- [Odoo](https://www.odoo.com/) · [ERPNext](https://erpnext.com/) · [Tryton](https://www.tryton.org/) — ERP open source en Python
- [pandas](https://pandas.pydata.org/) · [openpyxl](https://openpyxl.readthedocs.io/) — datos y reportes contables
- Consulta siempre la normativa tributaria **oficial y vigente de tu país**: las
  tasas y tramos cambian cada año.

> ⚠️ **Aviso:** este módulo es material educativo de programación, no asesoría
> contable ni tributaria. Valida siempre los cálculos con un profesional y con la
> normativa local vigente.

---

**Anterior:** [Módulo 06](06-bases-de-datos-semanticas.md) · **Volver al** [índice](../README.md)
