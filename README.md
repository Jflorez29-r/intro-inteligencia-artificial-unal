<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=190&color=0:0f2027,50:203a43,100:2c5364&text=Introducci%C3%B3n%20a%20la%20IA&fontColor=ffffff&fontSize=44&fontAlignY=36&desc=De%20reglas%20a%20agentes%20%C2%B7%20UNAL%20Medell%C3%ADn&descAlignY=58&descSize=18" alt="Introducción a la Inteligencia Artificial" />

<img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">

<a href="https://jflorez29-r.github.io/intro-inteligencia-artificial-unal/">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&pause=1200&color=2C5364&center=true&vCenter=true&width=600&lines=Sistemas+expertos+%C2%B7+Ontolog%C3%ADas+%C2%B7+L%C3%B3gica+difusa;Machine+learning+%C2%B7+Redes+neuronales;Difusi%C3%B3n+%C2%B7+LLMs+%C2%B7+Agentes+con+LangChain" alt="Typing SVG" />
</a>

Talleres y prácticas del curso **Introducción a la Inteligencia Artificial (3010476)**<br>
Facultad de Minas · Universidad Nacional de Colombia · Sede Medellín · 2026

<a href="https://jflorez29-r.github.io/intro-inteligencia-artificial-unal/"><img src="https://img.shields.io/badge/%F0%9F%8C%90%20Ver%20portafolio%20interactivo-2c5364?style=for-the-badge" alt="Ver portafolio interactivo"></a>

</div>

<table align="center">
  <tr>
    <td align="center"><b>11</b><br><sub>trabajos</sub></td>
    <td align="center"><b>32</b><br><sub>notebooks</sub></td>
    <td align="center"><b>17</b><br><sub>tests pasando</sub></td>
    <td align="center"><b>0.873</b><br><sub>F1 macro · riesgo de obesidad</sub></td>
    <td align="center"><b>5 tools</b><br><sub>agente · material de cálculo</sub></td>
  </tr>
</table>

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

Este repositorio reúne el trabajo práctico del curso, organizado en sus tres cortes: de la **IA simbólica** (reglas, ontologías, lógica difusa) al **machine learning** clásico y profundo, y de ahí a la **IA generativa y agéntica**. Los **talleres** son ejercicios individuales de aprendizaje; los **proyectos** se hicieron en equipo y cada uno ataca un problema concreto, con informe técnico y sustentación.

## Contenido

### Corte 1 · IA clásica
| Trabajo | Tipo | Temas | Stack |
|---|---|---|---|
| [Taller 1 · Sistemas expertos](01-ia-clasica/talleres/taller-1-sistemas-expertos) | Individual | Reglas, hechos, *salience*, encadenamiento hacia adelante | Experta |
| [Taller 2 · Ontologías](01-ia-clasica/talleres/taller-2-ontologias) | Individual | RDF, Turtle, SPARQL, inferencia OWL-RL | rdflib, owlrl |
| [Taller 3 · Lógica difusa](01-ia-clasica/talleres/taller-3-logica-difusa) | Individual | T-normas, inferencia Mamdani, defuzzificación | scikit-fuzzy, Excel |
| [**Asistente jurídico híbrido**](01-ia-clasica/practica-1-sistema-hibrido-juridico) | Proyecto en equipo | Sistema experto + lógica difusa + ontología, integrados y con tests | Experta, rdflib, scikit-fuzzy, pytest, uv |

### Corte 2 · Machine learning
| Trabajo | Tipo | Temas | Stack |
|---|---|---|---|
| [Taller 4 · Aprendizaje supervisado](02-machine-learning/talleres/taller-4-aprendizaje-supervisado) | Individual | Árboles CART, KNN, SVM, cálculos manuales | scikit-learn |
| [Taller 7 · No supervisado y métricas](02-machine-learning/talleres/taller-7-no-supervisado-y-metricas) | Individual | ROC/PR, K-Means, DBSCAN | scikit-learn |
| [Taller · Redes neuronales](02-machine-learning/talleres/taller-redes-neuronales) | Individual | Perceptrón, regularización, softmax, optimizadores | TensorFlow / Keras |
| [**Predicción de riesgo de obesidad**](02-machine-learning/practica-2-prediccion-obesidad) | Proyecto en equipo | 8 escenarios de preprocesamiento × 4 clasificadores + clustering | scikit-learn, imbalanced-learn, Keras |

### Corte 3 · IA generativa y agéntica
| Trabajo | Tipo | Temas | Stack |
|---|---|---|---|
| [Taller · CNN e IA generativa](03-ia-generativa-y-agentica/talleres/taller-cnn-ia-generativa) | Individual | CNN, data augmentation, auto-atención, GPT-2, APIs de LLMs | Keras, Transformers, Gemini, Groq |
| [Taller · Modelos de difusión](03-ia-generativa-y-agentica/talleres/taller-modelos-de-difusion) | Individual | Stable Diffusion, cross-attention, AdaLN, MM-DiT | PyTorch, Diffusers |
| [**Agente de material visual para cálculo**](03-ia-generativa-y-agentica/practica-3-agente-imagenes-calculo) | Proyecto en equipo | Agente con tools que genera, evalúa y regenera imágenes didácticas | LangChain, LangGraph, FLUX.1, Gemini |

## Destacados

<details open>
<summary><b>🤖 Agente de material visual para cálculo · genera, evalúa y regenera</b></summary>
<br>

Un agente LangGraph con 5 tools planifica una secuencia didáctica sobre la derivada, genera cada imagen con FLUX.1, la revisa con un LLM con visión y la regenera si no pasa la validación (máx. 3 intentos), con registro completo de sus decisiones.

En el caso de estudio **ninguna imagen final fue aprobada**: el agente detectó que el generador no dibujaba con precisión la secante, la tangente o el triángulo de pendiente, y se lo reportó al docente en vez de entregar material incorrecto.

<p align="center"><img src="03-ia-generativa-y-agentica/practica-3-agente-imagenes-calculo/salida/resumen_imagenes.png" alt="Imágenes del caso de estudio"></p>
</details>

<details>
<summary><b>📊 Predicción de riesgo de obesidad · 8 escenarios × 4 modelos, cifras verificadas</b></summary>
<br>

| Modelo | F1 macro máximo |
|---|---|
| Red neuronal | **0.873** (ROC-AUC 0.988) |
| Árbol de decisión | 0.846 |
| SVM (RBF) | 0.832 |
| KNN | 0.781 |

El balanceo con SMOTENC fue el factor de mayor impacto (árbol: 0.707 → 0.846). Una celda final compara 12 cifras del informe con la ejecución.
</details>

<details>
<summary><b>⚖️ Asistente jurídico híbrido · IA simbólica integrada y probada</b></summary>
<br>

Ontología OWL → razonador → traductor → motor de reglas, más un módulo difuso. Código modular en `src/` con **17 tests de pytest** en verde.
</details>

## Enfoque de datos
Aunque es un curso de IA, varios trabajos se apoyan en prácticas de ingeniería de datos:
- **Pipelines reproducibles**: preprocesamiento ajustado solo con entrenamiento, semillas fijas y verificación automática de cifras contra el informe (predicción de obesidad).
- **Datos semiestructurados**: modelado, carga, consulta (SPARQL) y enriquecimiento por inferencia de grafos RDF (Taller 2, asistente jurídico).
- **Extracción estructurada con LLMs**: salida JSON validada con esquemas (Taller CNN-IA generativa, agente de material visual).
- **Trazabilidad**: registro de cada decisión y llamada del agente (agente de material visual).
- **Código modular y probado**: paquetes `src/` con contratos entre módulos y `pytest` (asistente jurídico).

## Ejecución
Cada carpeta tiene su propio README con las dependencias e instrucciones. Para instalar todo de una vez:
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Los notebooks de deep learning y difusión están pensados para Google Colab con GPU. Los que usan APIs (Gemini, Groq, Hugging Face) leen las claves de variables de entorno; nunca se incluyen en el repositorio.

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)

Proyectos en equipo con Luisa María Rendón Grajales, Jerónimo Hoyos Botero ([@JeroHoyos](https://github.com/JeroHoyos)) 

<sub>Trabajo académico del curso dictado por el profesor Jaime Alberto Guzmán Luna. Los enunciados pertenecen al curso y no se incluyen aquí.</sub>

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=100&color=0:2c5364,100:0f2027&section=footer" alt="" />
</div>
