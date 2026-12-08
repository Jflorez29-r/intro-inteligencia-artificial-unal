<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Asistente jurídico híbrido con IA simbólica

Sistema de orientación jurídica inicial que, a partir de los hechos de un caso, determina **qué tipo de caso es, qué tan urgente es, qué autoridad debe atenderlo, qué norma lo respalda y qué medida de protección aplica**. Combina un motor de reglas, lógica difusa y una ontología con razonamiento semántico.

📄 [Informe técnico](informe.pdf) · 📓 [Notebook de demostración](practica_1_sistema_hibrido.ipynb)

## El problema
Una persona en situación de violencia intrafamiliar, en un conflicto de arrendamiento o en una disputa territorial muchas veces no sabe a qué entidad acudir ni qué tan urgente es su caso. Una primera orientación correcta (comisaría, inspección, juzgado) ahorra tiempo y, en casos de violencia, puede ser determinante.

## La solución
Cada paradigma resuelve una parte distinta del problema:

| Necesidad | Técnica | Por qué esa técnica |
|---|---|---|
| Representar el dominio (casos, personas, autoridades, normas, medidas) | **Ontología RDF/OWL + razonador OWL-RL** | El conocimiento vive en un grafo editable; el razonador deduce relaciones implícitas (p. ej., que una autoridad judicial también es autoridad) |
| Decidir la ruta jurídica | **Sistema experto (Experta)** | Reglas explicables y auditables, con prioridades (*salience*) para que los casos de violencia se atiendan primero |
| Graduar urgencia y viabilidad | **Lógica difusa (scikit-fuzzy)** | Los hechos reales son imprecisos ("riesgo alto", "algo de evidencia"); un valor graduado es más fiel que un sí/no |
| Conectar todo | **Traductor grafo → hechos** | El motor de reglas lee el grafo dinámicamente: agregar conocimiento al `.ttl` no requiere tocar el código Python |

```mermaid
flowchart LR
    TTL[(ontologia_juridica.ttl)] --> ONT[Ontología<br/>rdflib + OWL-RL]
    ONT -->|grafo inferido| TRAD[Traductor<br/>grafo → hechos]
    TRAD --> EXP[Sistema experto<br/>reglas + salience]
    DIF[Lógica difusa<br/>urgencia · viabilidad] --> EXP
    EXP --> OUT[Dictamen: tipo de caso, autoridad,<br/>norma y medida de protección]
```

## Decisiones de diseño
- **Contratos entre módulos** ([`docs/arquitectura_y_contratos.md`](docs/arquitectura_y_contratos.md)): cada módulo define qué recibe y qué entrega, para poder desarrollarlos en paralelo y en ramas separadas de git.
- **Sin conocimiento quemado en el código**: se exigió como prueba que un triple nuevo en el `.ttl` aparezca como hecho en el motor de reglas sin modificar Python.
- **Prioridad explícita por gravedad**: tres niveles de reglas (violencia → vivienda → territorial), cada una con su justificación documentada.
- **Compatibilidad**: `experta` no soporta Python moderno de fábrica; se documentó y aplicó el parche necesario ([`docs/compatibilidad_python_experta.md`](docs/compatibilidad_python_experta.md)).

## Calidad
- Código modular en `src/` (ontología, experto, integrador).
- **17 tests con pytest**, todos pasando: ontología, sistema experto y traductor.
- Dependencias fijadas con `uv` (`pyproject.toml` + `uv.lock`).

```bash
uv sync
uv run pytest tests/
jupyter notebook practica_1_sistema_hibrido.ipynb
```

## Limitaciones y próximos pasos
- Las reglas y la ontología fueron construidas por el equipo, sin validación de abogados; el sistema orienta y **no reemplaza asesoría legal**.
- Cubre tres tipos de caso y un conjunto acotado de normas.
- La entrada son hechos estructurados; un siguiente paso natural sería extraerlos de un relato en lenguaje natural con un LLM.
- El módulo difuso vive en el notebook; falta empaquetarlo en `src/difuso/` con sus tests.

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

<sub>Desarrollado en el curso Introducción a la Inteligencia Artificial · Universidad Nacional de Colombia, Sede Medellín · 2026.</sub>
