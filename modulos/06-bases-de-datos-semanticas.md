# Módulo 06 — Python y las bases de datos semánticas

> Objetivo: conectar lo aprendido con la **web semántica**, los **grafos de
> conocimiento** y las **bases de datos vectoriales** — el corazón de los avances
> recientes en programación e IA.

Este es el módulo que vincula Python con **cómo se representa y consulta el
significado** de los datos hoy.

---

## 1. ¿Qué es una base de datos "semántica"?

Una base de datos tradicional (SQL) guarda **filas y columnas**. Sabe que en la
celda hay "Madrid", pero no sabe *qué significa* "Madrid".

Una base de datos **semántica** guarda **el significado y las relaciones** entre
los datos. Hay dos grandes familias hoy:

| Familia | Idea central | Pregunta que responde bien |
|---------|--------------|----------------------------|
| **Grafos de conocimiento** (RDF, propiedades) | Datos como red de hechos conectados | "¿Qué relación hay entre A y B?" |
| **Bases vectoriales** (embeddings) | Datos como puntos en un espacio de significado | "¿Qué se parece a esto?" |

Ambas se manejan principalmente desde **Python**, y a menudo se combinan.

---

## 2. Grafos de conocimiento y RDF

### El modelo: tripletas

La web semántica representa el conocimiento como **tripletas**:

```
(sujeto)  →  (predicado)  →  (objeto)
 Madrid    es capital de     España
 Madrid    tiene población   3300000
```

Millones de tripletas forman un **grafo de conocimiento** (como el que usan
Google, Wikidata o las grandes empresas). El estándar se llama **RDF** (Resource
Description Framework), de la W3C.

### En Python: `rdflib`

```python
# pip install rdflib
from rdflib import Graph, Literal, URIRef, Namespace
from rdflib.namespace import RDF

g = Graph()
EJ = Namespace("http://ejemplo.org/")

# Añadir tripletas: (sujeto, predicado, objeto)
g.add((EJ.Madrid, RDF.type, EJ.Ciudad))
g.add((EJ.Madrid, EJ.capitalDe, EJ.España))
g.add((EJ.Madrid, EJ.poblacion, Literal(3300000)))

for sujeto, predicado, objeto in g:
    print(sujeto, predicado, objeto)
```

### Consultar el grafo: SPARQL

Igual que SQL consulta tablas, **SPARQL** consulta grafos:

```python
consulta = """
SELECT ?ciudad WHERE {
    ?ciudad <http://ejemplo.org/capitalDe> <http://ejemplo.org/España> .
}
"""
for fila in g.query(consulta):
    print(fila.ciudad)   # http://ejemplo.org/Madrid
```

Wikidata expone un endpoint SPARQL público: desde Python puedes preguntar
"todos los premios Nobel nacidos en España" y recibir datos estructurados.

➡️ Ejemplo completo en [`ejemplos/06_grafo_semantico.py`](../ejemplos/06_grafo_semantico.py).

---

## 3. Embeddings y bases de datos vectoriales

Este es **el avance que conecta la web semántica con los LLM** de los últimos años.

### La idea: convertir significado en números

Un **embedding** es una lista de números (un vector) que representa el
*significado* de un texto. Textos parecidos producen vectores cercanos.

```
"perro"      → [0.21, -0.05, 0.88, ...]
"cachorro"   → [0.19, -0.02, 0.85, ...]   ← cerca de "perro"
"impuestos"  → [-0.7, 0.4, 0.1, ...]      ← lejos
```

La "cercanía" se mide con **similitud del coseno**. Buscar por significado en vez
de por palabras exactas se llama **búsqueda semántica**.

### En Python

```python
# pip install sentence-transformers
from sentence_transformers import SentenceTransformer, util

modelo = SentenceTransformer("all-MiniLM-L6-v2")

frases = ["Me encanta programar en Python",
          "Adoro escribir código",
          "El gato duerme en el sofá"]

vectores = modelo.encode(frases)

# ¿Cuán parecidas son la frase 0 y la 1?
print(util.cos_sim(vectores[0], vectores[1]))   # alto (~0.7)
print(util.cos_sim(vectores[0], vectores[2]))   # bajo
```

### Bases de datos vectoriales

Cuando tienes millones de vectores necesitas una base de datos especializada que
encuentre los más parecidos en milisegundos. Las más usadas desde Python:

| Base vectorial | Nota |
|----------------|------|
| **FAISS** (Meta) | Librería local, muy rápida |
| **Chroma** | Ligera, pensada para empezar |
| **Qdrant**, **Weaviate**, **Milvus** | Servidores escalables |
| **pgvector** | Extensión de PostgreSQL: vectores en tu SQL de siempre |

```python
# Ejemplo conceptual con Chroma
# pip install chromadb
import chromadb

cliente = chromadb.Client()
coleccion = cliente.create_collection("documentos")

coleccion.add(
    documents=["Python es genial", "Los gatos duermen mucho"],
    ids=["doc1", "doc2"]
)

# Búsqueda por significado, no por palabras exactas
resultado = coleccion.query(query_texts=["lenguajes de programación"], n_results=1)
print(resultado["documents"])   # [['Python es genial']]
```

---

## 4. Cómo se une todo: RAG

Aquí se cierra el círculo con el [Módulo 05](05-python-en-la-actualidad.md). El
patrón **RAG** combina bases semánticas y LLM, todo desde Python:

```
   Tus documentos
        │  (1) embeddings
        ▼
  Base vectorial  ──(2) guardas los vectores
        │
 Pregunta usuario ──(3) la conviertes en vector
        │
        ▼  (4) recuperas los fragmentos más parecidos
  Fragmentos relevantes ──(5) + pregunta────►  LLM  ──► Respuesta fundamentada
```

Esto permite que un modelo responda usando **tus datos privados y actualizados**,
sin reentrenarlo. Es la arquitectura detrás de la mayoría de asistentes y
buscadores inteligentes actuales.

Frameworks que orquestan esto en Python: **LangChain** y **LlamaIndex**.

---

## 5. Python y los lenguajes que se usan hoy

Las bases semánticas son un ejemplo perfecto de cómo Python convive con otros
lenguajes y estándares modernos:

| Capa | Tecnología | Lenguaje real |
|------|-----------|---------------|
| Consulta de grafos | SPARQL | (lenguaje de consulta, W3C) |
| Consulta de tablas | SQL / pgvector | (lenguaje de consulta) |
| Cálculo de vectores | FAISS, modelos | C++ / CUDA |
| Motores vectoriales rápidos | Qdrant | **Rust** |
| Orquestación y lógica | LangChain, tu código | **Python** |
| Interfaz/API | FastAPI + JSON | Python ↔ JavaScript |

Python no compite con estos lenguajes: **los coordina**. Tú escribes en la capa
legible y delegas el trabajo pesado a motores en C++, CUDA o Rust.

---

## 6. Panorama: por qué esto importa

Los avances de los últimos años —LLM, búsqueda semántica, grafos de
conocimiento— comparten una idea: **representar el significado**, no solo
almacenar datos. Y Python es el lenguaje desde el que la mayoría de
programadores accede a todo ello.

Dominar lo de los módulos 1-4 te da la base; entender los módulos 5-6 te sitúa en
**el presente y el futuro inmediato de la programación**.

---

## Ejercicios

1. Instala `rdflib` y crea un grafo con 5 tripletas sobre tu ciudad. Consúltalo
   con SPARQL.
2. Instala `sentence-transformers` y mide la similitud entre 5 frases tuyas.
   ¿Cuáles agrupa el modelo?
3. Investiga: ¿qué diferencia hay entre una base **vectorial** y un **grafo de
   conocimiento**? ¿Cuándo usarías cada una? Escribe tu respuesta en 5 líneas.

➡️ Ejemplo de referencia en [`ejemplos/06_grafo_semantico.py`](../ejemplos/06_grafo_semantico.py).

---

## Para seguir aprendiendo

- [Documentación oficial de Python](https://docs.python.org/es/3/)
- [rdflib](https://rdflib.readthedocs.io/) · [Wikidata SPARQL](https://query.wikidata.org/)
- [sentence-transformers](https://www.sbert.net/) · [Chroma](https://www.trychroma.com/)
- [LangChain](https://python.langchain.com/) · [LlamaIndex](https://www.llamaindex.ai/)

---

**Anterior:** [Módulo 05](05-python-en-la-actualidad.md) · **Volver al** [índice](../README.md)
