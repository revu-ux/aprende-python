"""Módulo 06 — Bases de datos semánticas. Ejemplo de referencia.

Construye un pequeño grafo de conocimiento RDF y lo consulta con SPARQL.

Requiere:  pip install rdflib
"""

from rdflib import Graph, Literal, Namespace
from rdflib.namespace import RDF


def construir_grafo() -> Graph:
    """Crea un grafo con tripletas (sujeto, predicado, objeto)."""
    g = Graph()
    ej = Namespace("http://ejemplo.org/")
    g.bind("ej", ej)

    # Madrid es una ciudad, capital de España, con cierta población.
    g.add((ej.Madrid, RDF.type, ej.Ciudad))
    g.add((ej.Madrid, ej.capitalDe, ej.España))
    g.add((ej.Madrid, ej.poblacion, Literal(3_300_000)))

    # Barcelona es otra ciudad de España.
    g.add((ej.Barcelona, RDF.type, ej.Ciudad))
    g.add((ej.Barcelona, ej.estaEn, ej.España))
    g.add((ej.Barcelona, ej.poblacion, Literal(1_600_000)))

    return g


def listar_ciudades(g: Graph) -> None:
    """Consulta SPARQL: todas las entidades de tipo Ciudad."""
    consulta = """
    PREFIX ej: <http://ejemplo.org/>
    SELECT ?ciudad ?poblacion WHERE {
        ?ciudad a ej:Ciudad .
        ?ciudad ej:poblacion ?poblacion .
    }
    ORDER BY DESC(?poblacion)
    """
    print("Ciudades en el grafo (por población):")
    for fila in g.query(consulta):
        nombre = str(fila.ciudad).split("/")[-1]
        print(f"  - {nombre}: {int(fila.poblacion):,} habitantes")


if __name__ == "__main__":
    grafo = construir_grafo()
    print(f"El grafo tiene {len(grafo)} tripletas.\n")
    listar_ciudades(grafo)
