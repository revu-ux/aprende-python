# Módulo 05 — Python en la actualidad: cómo cambió la redacción de código

> Objetivo: entender la **implicancia de Python en la programación de los últimos
> años** y cómo la IA transformó la forma en que escribimos código.

Este módulo es menos sintaxis y más **contexto**: dónde está hoy Python y por qué
importa lo que aprendiste en los módulos anteriores.

---

## 1. Una línea de tiempo del Python moderno

| Periodo | Hito | Consecuencia en la redacción de código |
|---------|------|----------------------------------------|
| **2008** | Python 3.0 | Ruptura limpia con Python 2; Unicode por defecto |
| **2012–2015** | Auge de `pandas` / `NumPy` / Jupyter | Python se vuelve el estándar de la ciencia de datos |
| **2015** | *Type hints* (PEP 484) | El código gana tipos opcionales: más seguro y autodocumentado |
| **2016** | f-strings (PEP 498) | Cadenas legibles; desaparece el formateo antiguo |
| **2018–2020** | `PyTorch` / `TensorFlow` maduran | Casi toda la investigación en IA se escribe en Python |
| **2020** | Python 3.9–3.10 | `match/case`, mejores mensajes de error, tipos más simples |
| **2022** | ChatGPT y los LLM | La IA empieza a **escribir y revisar código** con nosotros |
| **2023–hoy** | Asistentes de código + RAG + bases vectoriales | El programador pasa de "teclear" a **dirigir y revisar** |

La conclusión: **Python ganó porque es legible**, y la legibilidad se volvió aún
más valiosa cuando las máquinas también empezaron a leer y escribir nuestro código.

---

## 2. El estilo de código que se espera hoy

Lo que en 2015 era opcional, hoy es estándar profesional:

### Type hints en todas partes

```python
def promedio(numeros: list[float]) -> float:
    return sum(numeros) / len(numeros)
```

Editores como VS Code y herramientas como **`mypy`** o **`pyright`** usan estos
tipos para avisarte de errores **antes de ejecutar**. Y los asistentes de IA los
aprovechan para entender tu intención.

### Formateadores y linters automáticos

Ya no se discute el estilo: lo decide una herramienta.

```bash
pip install ruff        # linter + formateador ultrarrápido (escrito en Rust)
ruff format .           # formatea todo el proyecto
ruff check .            # detecta problemas
```

**`ruff`** (2023) reemplazó en un solo programa a `black`, `flake8`, `isort` y
varios más. Es un ejemplo de la tendencia actual: **herramientas Python escritas
en Rust** para ganar velocidad (ver también `uv` para gestión de paquetes).

### Entornos reproducibles

```bash
pip freeze > requirements.txt   # congela las versiones exactas
```

Que tu código "funcione en mi máquina" ya no basta: debe funcionar igual en la
de cualquiera y en la nube.

---

## 3. La gran transformación: programar **con** inteligencia artificial

Desde 2022, la IA generativa cambió el día a día del programador. Conceptos que
ya forman parte del oficio:

### Autocompletado y generación

Asistentes como **GitHub Copilot**, **Claude Code** o **Cursor** generan
funciones completas a partir de un comentario o una firma con type hints. Cuanto
**más claro y tipado** sea tu código, mejor lo entienden.

> Por eso los módulos 1-4 insistieron en nombres claros, type hints y docstrings:
> no son adorno, son la **interfaz con la IA** que ahora colabora contigo.

### El nuevo rol del programador

El trabajo se desplaza de *escribir cada línea* hacia:

1. **Especificar** bien el problema (prompt, tipos, tests).
2. **Revisar** críticamente lo que genera la IA (no todo es correcto).
3. **Integrar y mantener** el sistema completo.

Saber leer y juzgar código es hoy más importante que teclear rápido.

### RAG: dar contexto a los modelos

Los LLM no conocen *tus* datos. La técnica **RAG** (Retrieval-Augmented
Generation, "generación aumentada por recuperación") soluciona esto:

1. Conviertes tus documentos en vectores (*embeddings*).
2. Los guardas en una **base de datos vectorial/semántica**.
3. Cuando preguntas algo, recuperas los fragmentos relevantes y se los das al modelo.

Este puente entre Python, los LLM y las **bases de datos semánticas** es el tema
del [Módulo 06](06-bases-de-datos-semanticas.md).

---

## 4. Python como "lenguaje pegamento" de la IA

Hoy un proyecto típico de IA combina varios lenguajes y Python los orquesta:

```
┌─────────────────────────────────────────────┐
│  Python  →  capa que tú escribes y lees      │
│     │                                         │
│     ├── PyTorch / TensorFlow  (núcleo en C++/CUDA)
│     ├── pandas / NumPy        (núcleo en C)
│     ├── ruff / uv             (núcleo en Rust)
│     └── APIs de LLM           (modelos en la nube)
└─────────────────────────────────────────────┘
```

La parte pesada corre en C, C++, CUDA o Rust. **Python es la capa legible** desde
la que diriges todo. Por eso aprenderlo bien sigue siendo la mejor inversión.

---

## 5. Buenas prácticas modernas (resumen)

- ✅ Usa **type hints** y **docstrings**: ayudan a humanos, herramientas e IA.
- ✅ Formatea con **`ruff`**; no discutas el estilo a mano.
- ✅ Escribe **tests** (`pytest`): tu red de seguridad cuando la IA o tú cambian código.
- ✅ Usa **entornos virtuales** y fija dependencias.
- ✅ **Revisa** todo lo que genere un asistente: tú eres responsable del código.
- ✅ Nombres claros > comentarios que explican código confuso.

---

## Ejercicios (reflexión + práctica)

1. Instala `ruff` y pásalo sobre tus soluciones de los módulos anteriores.
2. Añade type hints a una de tus funciones del Módulo 03.
3. Piensa: ¿qué partes de tu trabajo delegarías a una IA y cuáles revisarías
   siempre tú? Escríbelo en un comentario al final de un archivo.

---

**Anterior:** [Módulo 04](04-poo-y-errores.md) · **Siguiente:** [Módulo 06 — Bases de datos semánticas](06-bases-de-datos-semanticas.md)
