<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Práctica 1 · Sistema híbrido de asistencia jurídica

**Corte 1 · IA Clásica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín) · Grupo 1 · Equipo 5

Sistema que combina los tres paradigmas clásicos de la IA simbólica aplicados a la orientación jurídica: un **sistema experto** basado en reglas, un **módulo de lógica difusa** para variables imprecisas y una **ontología RDF/OWL** con razonamiento semántico, unidos por un **traductor** que convierte el grafo de conocimiento en hechos del motor de reglas.

## Arquitectura

```mermaid
flowchart LR
    TTL[(ontologia_juridica.ttl)] --> ONT[Ontología<br/>rdflib + OWL-RL]
    ONT -->|tripletas inferidas| TRAD[Integrador<br/>traductor Grafo → Hechos]
    TRAD --> EXP[Sistema experto<br/>Experta: reglas + salience]
    DIF[Lógica difusa<br/>scikit-fuzzy] --> EXP
    EXP --> OUT[Recomendación jurídica]
```

```text
practica-1-sistema-hibrido-juridico/
├── practica_1_sistema_hibrido.ipynb   # Notebook principal: demo de los 3 módulos + integración
├── informe.pdf                        # Informe técnico entregado
├── ontologia_juridica.ttl             # Ontología final (Turtle)
├── data/ontologia_juridica.ttl        # Versión usada por los tests
├── src/
│   ├── experto/      # Hechos, base de conocimiento y motor de inferencia (Experta)
│   ├── ontologia/    # Carga del grafo y razonador OWL-RL
│   ├── integrador/   # Traductor dinámico Grafo RDF → hechos de Experta
│   └── difuso/       # (la lógica difusa vive en el notebook)
├── tests/            # Pruebas automatizadas con pytest
├── docs/             # Contratos entre módulos, notas de compatibilidad y plan de trabajo
└── laboratorio_experto.py             # Prototipo individual del sistema experto
```

## Qué hace cada módulo
- **Sistema experto** — hechos tipados, reglas jurídicas con prioridades (*salience*) y control de bucles para evitar disparos repetidos.
- **Lógica difusa** — variables lingüísticas, modificadores (*muy*, *algo*), reglas difusas y defuzzificación para graduar la severidad de un caso.
- **Ontología** — clases y propiedades del dominio jurídico en Turtle; el razonador OWL-RL deriva relaciones implícitas.
- **Integrador** — lee el grafo ya razonado y declara dinámicamente los hechos en el motor de reglas, de modo que el conocimiento del dominio no queda “quemado” en el código.

## Cómo ejecutar
```bash
uv sync                 # o: pip install experta rdflib owlrl scikit-fuzzy numpy matplotlib pytest
uv run pytest tests/    # pruebas de ontología, sistema experto y traductor
jupyter notebook practica_1_sistema_hibrido.ipynb
```
Ver [`docs/compatibilidad_python_experta.md`](docs/compatibilidad_python_experta.md) para los detalles de compatibilidad de `experta` con Python moderno.

## Mi aporte
- **Módulo de ontología completo**: modelado del dominio jurídico en Turtle, carga del grafo y razonamiento con OWL-RL (`src/ontologia/`, `ontologia_juridica.ttl`, `tests/test_ontologia.py`).
- **Sistema basado en reglas**: aportes al módulo del sistema experto (`src/experto/`).

## Equipo
| Integrante | GitHub |
|---|---|
| Luisa María Rendón Grajales | — |
| Jerónimo Hoyos Botero | [@JeroHoyos](https://github.com/JeroHoyos) |
| Juanita Valentina Rosero Rosero | — |
| Rafael Junior Flórez Rivera | [@Jflorez29-r](https://github.com/Jflorez29-r) |

## Stack
Python 3.10+ · `experta` · `rdflib` · `owlrl` · `scikit-fuzzy` · `pytest` · `uv`
