<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="150" alt="Universidad Nacional de Colombia">
</p>

<h1 align="center">Introducción a la Inteligencia Artificial</h1>

<p align="center">
  Talleres y prácticas del curso <b>Introducción a la Inteligencia Artificial (3010476)</b><br>
  Facultad de Minas · Universidad Nacional de Colombia · Sede Medellín · 2026
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white" alt="TensorFlow">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white" alt="PyTorch">
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?logo=huggingface&logoColor=black" alt="Hugging Face">
  <img src="https://img.shields.io/badge/RDF%20%2F%20SPARQL-0B5394" alt="RDF / SPARQL">
</p>

---

Este repositorio reúne el trabajo práctico del curso, organizado en sus tres cortes: de la **IA simbólica** (reglas, ontologías, lógica difusa) al **machine learning** clásico y profundo, y de ahí a la **IA generativa y agéntica**. Los **talleres** son individuales; las **prácticas** son proyectos en equipo con informe y sustentación.

## Contenido

### Corte 1 · IA clásica
| Trabajo | Tipo | Temas | Stack |
|---|---|---|---|
| [Taller 1 · Sistemas expertos](01-ia-clasica/talleres/taller-1-sistemas-expertos) | Individual | Reglas, hechos, *salience*, encadenamiento hacia adelante | Experta |
| [Taller 2 · Ontologías](01-ia-clasica/talleres/taller-2-ontologias) | Individual | RDF, Turtle, SPARQL, inferencia OWL-RL | rdflib, owlrl |
| [Taller 3 · Lógica difusa](01-ia-clasica/talleres/taller-3-logica-difusa) | Individual | T-normas, inferencia Mamdani, defuzzificación | scikit-fuzzy, Excel |
| [**Práctica 1 · Sistema híbrido jurídico**](01-ia-clasica/practica-1-sistema-hibrido-juridico) | Equipo | Sistema experto + lógica difusa + ontología, integrados y con tests | Experta, rdflib, scikit-fuzzy, pytest, uv |

### Corte 2 · Machine learning
| Trabajo | Tipo | Temas | Stack |
|---|---|---|---|
| [Taller 4 · Aprendizaje supervisado](02-machine-learning/talleres/taller-4-aprendizaje-supervisado) | Individual | Árboles CART, KNN, SVM, cálculos manuales | scikit-learn |
| [Taller 7 · No supervisado y métricas](02-machine-learning/talleres/taller-7-no-supervisado-y-metricas) | Individual | ROC/PR, K-Means, DBSCAN | scikit-learn |
| [Taller · Redes neuronales](02-machine-learning/talleres/taller-redes-neuronales) | Individual | Perceptrón, regularización, softmax, optimizadores | TensorFlow / Keras |
| [**Práctica 2 · Predicción de obesidad**](02-machine-learning/practica-2-prediccion-obesidad) | Equipo | 8 escenarios de preprocesamiento × 4 clasificadores + clustering | scikit-learn, imbalanced-learn, Keras |

### Corte 3 · IA generativa y agéntica
| Trabajo | Tipo | Temas | Stack |
|---|---|---|---|
| [Taller · CNN e IA generativa](03-ia-generativa-y-agentica/talleres/taller-cnn-ia-generativa) | Individual | CNN, data augmentation, auto-atención, GPT-2, APIs de LLMs | Keras, Transformers, Gemini, Groq |
| [Taller · Modelos de difusión](03-ia-generativa-y-agentica/talleres/taller-modelos-de-difusion) | Individual | Stable Diffusion, cross-attention, AdaLN, MM-DiT | PyTorch, Diffusers |
| [**Práctica 3 · Agente de imágenes para cálculo**](03-ia-generativa-y-agentica/practica-3-agente-imagenes-calculo) | Equipo | Agente con tools que genera, evalúa y regenera imágenes | LangChain, LangGraph, FLUX.1, Gemini |

## Enfoque de datos
Aunque es un curso de IA, varios trabajos se apoyan en prácticas de ingeniería de datos:
- **Pipelines reproducibles**: preprocesamiento ajustado solo con entrenamiento, semillas fijas y verificación automática de cifras contra el informe (Práctica 2).
- **Datos semiestructurados**: modelado, carga, consulta (SPARQL) y enriquecimiento por inferencia de grafos RDF (Taller 2, Práctica 1).
- **Extracción estructurada con LLMs**: salida JSON validada con esquemas (Taller CNN-IA generativa, Práctica 3).
- **Trazabilidad**: registro de cada decisión y llamada del agente (Práctica 3).
- **Código modular y probado**: paquetes `src/` con contratos entre módulos y `pytest` (Práctica 1).

## Ejecución
Cada carpeta tiene su propio README con las dependencias e instrucciones. Para instalar todo de una vez:
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Los notebooks de deep learning y difusión están pensados para Google Colab con GPU. Los que usan APIs (Gemini, Groq, Hugging Face) leen las claves de variables de entorno; nunca se incluyen en el repositorio.

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)

Prácticas en equipo con Luisa María Rendón Grajales, Jerónimo Hoyos Botero ([@JeroHoyos](https://github.com/JeroHoyos)) y Juanita Valentina Rosero Rosero.

<sub>Trabajo académico del curso dictado por el profesor Jaime Alberto Guzmán Luna. Los enunciados pertenecen al curso y no se incluyen aquí.</sub>
