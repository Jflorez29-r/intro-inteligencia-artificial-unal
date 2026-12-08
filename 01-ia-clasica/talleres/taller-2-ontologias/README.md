<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller 2 · Ontologías, RDF y razonamiento semántico

**Corte 1 · IA Clásica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Modelar conocimiento como grafos RDF, consultarlo con SPARQL y derivar hechos nuevos mediante razonamiento RDFS/OWL-RL.

## Contenido
- [`taller_2_ontologias.ipynb`](taller_2_ontologias.ipynb): 13 ejercicios resueltos.
  - Construcción de tripletas con `rdflib` (clases, propiedades, literales tipados).
  - Serialización y carga de grafos en **Turtle**.
  - Consultas **SPARQL** (filtros, joins entre autores y obras).
  - Jerarquías con `rdfs:subClassOf` / `rdfs:subPropertyOf` e inferencia con **OWL-RL** (análisis de las tripletas nuevas generadas por el razonador).
- [`libros.ttl`](libros.ttl): ontología pequeña de libros y autores usada en los ejercicios.

## Por qué es relevante para datos
Los grafos RDF son un modelo de datos semiestructurado: el taller cubre el ciclo completo **modelar → cargar → consultar → enriquecer por inferencia**, el mismo patrón de un *knowledge graph* en un pipeline de datos.

## Stack
Python 3 · `rdflib` · `owlrl` · SPARQL · Turtle

## Cómo ejecutar
```bash
pip install rdflib owlrl
jupyter notebook taller_2_ontologias.ipynb
```

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
