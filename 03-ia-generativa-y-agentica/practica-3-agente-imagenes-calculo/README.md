<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Práctica 3 · Agente que crea y revisa imágenes para enseñar cálculo

**Corte 3 · IA Generativa y Agéntica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín) · Grupo 1 · Equipo 5

Agente conversacional que, a partir de lo que pide un docente, **planifica** una secuencia de imágenes didácticas sobre la derivada, las **genera** con FLUX.1, las **analiza** con un LLM con visión, **valida** su consistencia matemática y regenera las que fallan. Cada imagen muestra una situación real a la izquierda y el diagrama matemático que la explica a la derecha.

📄 [Documento de diseño](documento_diseno.pdf) · 🎥 [Video pitch](https://youtu.be/ryY_GhJii_s) · 📓 [Notebook](practica_3_agente_imagenes_calculo.ipynb)

<p align="center"><img src="salida/resumen_imagenes.png" alt="Imágenes finales generadas por el agente"></p>

## Diseño del agente
```mermaid
flowchart LR
    D[Docente] <--> A[Agente LangChain / LangGraph]
    A --> T1[planificar_secuencia]
    A --> T2[generar_imagen_flux<br/>FLUX.1-schnell]
    A --> T3[analizar_imagen<br/>LLM con visión]
    A --> T4[validar_consistencia]
    A --> T5[resolver_problema]
    T3 -->|no aprueba| T2
    A --> S[(Traza + salida)]
```
- **5 tools** tipadas con esquemas `pydantic` y salida estructurada.
- Máximo **3 intentos por imagen**: el análisis de cada intento alimenta el prompt del siguiente.
- **Trazabilidad**: cada decisión, llamada a tool y respuesta del LLM queda registrada con marca de tiempo.

## Caso de estudio
La derivada para grado once con situaciones de Colombia (teleférico, tanque de agua, río, carro…): 5 imágenes finales en [`salida/imagenes/`](salida/imagenes/) y los 15 intentos en [`salida/intentos/`](salida/intentos/).

## Stack
Python 3 · `langchain` · `langgraph` · `langchain-google-genai` (Gemini) · `langchain-groq` · `gradio_client` (FLUX.1-schnell en Hugging Face Spaces) · `pydantic` · `pandas`

## Cómo ejecutar
1. Copiar `.env.example` a `.env` y completar `GOOGLE_API_KEY`, `GROQ_API_KEY` y `HF_TOKEN`.
2. Abrir el notebook y ejecutar todas las celdas (la primera instala las dependencias).

## Equipo
| Integrante | GitHub |
|---|---|
| Luisa María Rendón Grajales | — |
| Jerónimo Hoyos Botero | [@JeroHoyos](https://github.com/JeroHoyos) |
| Rafael Junior Flórez Rivera | [@Jflorez29-r](https://github.com/Jflorez29-r) |
