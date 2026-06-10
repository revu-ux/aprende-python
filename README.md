# Aprende Python en pocos módulos 🐍

Un curso breve y práctico para aprender **lo fundamental de Python** y entender
su **implicancia en la redacción de código actual**: desde la sintaxis básica
hasta su rol en las **bases de datos semánticas**, los modelos de lenguaje y el
ecosistema de programación de los últimos años.

> Pensado para leerse de principio a fin en pocas tardes y como material de
> consulta para un repositorio público de GitHub.

---

## ¿Para quién es esto?

- Personas que **empiezan a programar** y quieren una ruta clara.
- Programadores de otros lenguajes que necesitan **Python rápido**.
- Quien quiera entender **por qué Python domina** la IA, los datos y la web semántica hoy.

No necesitas conocimientos previos. Solo curiosidad y ganas de escribir código.

---

## Ruta de aprendizaje

| Módulo | Tema | Qué aprenderás |
|--------|------|----------------|
| [01](modulos/01-fundamentos.md) | **Fundamentos** | Variables, tipos, operadores, entrada/salida |
| [02](modulos/02-control-y-estructuras.md) | **Control y estructuras de datos** | Condicionales, bucles, listas, diccionarios |
| [03](modulos/03-funciones-y-modulos.md) | **Funciones y módulos** | Reutilizar código, organizar proyectos |
| [04](modulos/04-poo-y-errores.md) | **POO y manejo de errores** | Clases, objetos, excepciones |
| [05](modulos/05-python-en-la-actualidad.md) | **Python hoy** | Type hints, IA en la redacción de código, buenas prácticas modernas |
| [06](modulos/06-bases-de-datos-semanticas.md) | **Bases de datos semánticas** | RDF, SPARQL, grafos de conocimiento, embeddings, vector DBs |
| [07](modulos/07-python-en-empresa-erp-contabilidad.md) | **Python en la empresa** | ERP, contabilidad, costos y tributación para PYMES |

Cada módulo tiene su **teoría**, **ejemplos** y **ejercicios**.
Los ejemplos ejecutables están en la carpeta [`ejemplos/`](ejemplos/).

---

## Cómo usar este repositorio

```bash
# 1. Clona el repositorio
git clone https://github.com/<tu-usuario>/aprende-python.git
cd aprende-python

# 2. (Opcional) Crea un entorno virtual aislado
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

# 3. Ejecuta un ejemplo
python ejemplos/01_hola_mundo.py
```

Necesitas **Python 3.10 o superior**. Compruébalo con:

```bash
python --version
```

Descárgalo en [python.org](https://www.python.org/downloads/).

---

## ¿Por qué Python en los últimos años?

Python pasó de ser "un lenguaje cómodo" a ser **la lengua franca de la
programación moderna**. Tres olas explican su dominio actual:

1. **Datos y ciencia (2012–2018):** `NumPy`, `pandas`, `Jupyter` lo convierten
   en el estándar del análisis de datos.
2. **Inteligencia artificial (2018–2022):** `PyTorch` y `TensorFlow` hacen que
   casi toda la investigación en IA se escriba en Python.
3. **IA generativa y web semántica (2022–hoy):** los LLM (modelos de lenguaje),
   las **bases de datos vectoriales** y los **grafos de conocimiento** se
   orquestan principalmente desde Python.

El módulo [05](modulos/05-python-en-la-actualidad.md) y el
[06](modulos/06-bases-de-datos-semanticas.md) profundizan en esta evolución y en
cómo **la IA cambió la forma en que escribimos código**.

---

## Estructura del proyecto

```
aprende-python/
├── README.md                 # Este archivo
├── LICENSE                   # Licencia MIT
├── .gitignore                # Archivos ignorados por Git
├── requirements.txt          # Dependencias opcionales de los ejemplos avanzados
├── modulos/                  # Teoría módulo por módulo
│   ├── 01-fundamentos.md
│   ├── 02-control-y-estructuras.md
│   ├── 03-funciones-y-modulos.md
│   ├── 04-poo-y-errores.md
│   ├── 05-python-en-la-actualidad.md
│   ├── 06-bases-de-datos-semanticas.md
│   └── 07-python-en-empresa-erp-contabilidad.md
├── ejemplos/                 # Código ejecutable
│   ├── 01_hola_mundo.py
│   ├── 02_estructuras.py
│   ├── 03_funciones.py
│   ├── 04_poo.py
│   ├── 06_grafo_semantico.py
│   └── 07_pyme_costos_tributos.py
└── .github/                  # Plantillas para GitHub
```

---

## Contribuir

¿Encontraste un error o quieres añadir un ejercicio? Las contribuciones son
bienvenidas. Abre un *issue* o un *pull request*.

## Licencia

Distribuido bajo licencia [MIT](LICENSE). Úsalo, modifícalo y compártelo.
