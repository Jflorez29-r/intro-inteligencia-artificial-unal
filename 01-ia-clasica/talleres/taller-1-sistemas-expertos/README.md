<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller 1 · Sistemas Expertos con Experta

**Corte 1 · IA Clásica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Construir y analizar sistemas basados en reglas con la librería [Experta](https://github.com/nilp0inter/experta) (motor tipo CLIPS/RETE en Python): declaración de hechos, reglas con patrones, resolución de conflictos por *salience* y encadenamiento hacia adelante.

## Contenido

| Notebook | Problema | Conceptos trabajados |
|---|---|---|
| [`ejercicio_1.ipynb`](ejercicio_1.ipynb) | Diagnóstico de fallas de un vehículo a partir de síntomas | `Fact`, `Rule`, `salience`, hechos intermedios (`RepairAction`), estrategia de resolución de conflictos |
| [`ejercicio_2.ipynb`](ejercicio_2.ipynb) | Árbol genealógico: inferencia de abuelos/abuelas | Encadenamiento de reglas en varios niveles, control de ciclos infinitos |
| [`ejercicio_3.ipynb`](ejercicio_3.ipynb) | Diagnóstico con umbral de coincidencia y recomendaciones | Interacción entre reglas de diagnóstico y de recomendación |

Cada notebook incluye el código ejecutado y las respuestas argumentadas a las preguntas del taller (efecto de cambiar la saliencia, qué pasa al quitarla, especificidad como criterio de resolución, etc.).

## Stack
Python 3 · `experta`

## Cómo ejecutar
```bash
pip install experta
jupyter notebook ejercicio_1.ipynb
```
> `experta` requiere Python ≤ 3.9 o un parche de compatibilidad (`collections.abc`); los notebooks incluyen el ajuste necesario.

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
