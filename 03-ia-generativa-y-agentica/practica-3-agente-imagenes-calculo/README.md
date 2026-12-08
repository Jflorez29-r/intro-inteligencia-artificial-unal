<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Agente generador de material visual para enseñar cálculo

Agente conversacional que crea secuencias de imágenes didácticas para clases de cálculo: cada imagen pone una **situación cotidiana de Colombia** junto al **diagrama matemático** que la explica. El agente no solo genera: **evalúa su propio resultado, regenera lo que falla y le dice al docente con honestidad qué material sirve y cuál no**.

📄 [Documento de diseño](documento_diseno.pdf) · 🎥 [Video pitch](https://youtu.be/ryY_GhJii_s) · 📓 [Notebook](practica_3_agente_imagenes_calculo.ipynb)

<p align="center"><img src="salida/resumen_imagenes.png" alt="Imágenes finales del caso de estudio"></p>

## El problema
Los conceptos de cálculo (pendiente, recta tangente, derivada) se entienden mejor cuando se ven en algo conocido: un metrocable, un tanque que se llena, un río. Preparar ese material a mano toma horas, y los generadores de imágenes producen ilustraciones atractivas pero **matemáticamente imprecisas**. Usarlas sin revisar puede enseñar mal el concepto.

## La solución
Un agente con LangChain/LangGraph que conversa con el docente (nivel, tema, contexto) y orquesta 5 herramientas:

```mermaid
flowchart LR
    D[Docente] <--> A[Agente]
    A --> T1[planificar_secuencia]
    A --> T2[generar_imagen_flux<br/>FLUX.1-schnell]
    A --> T3[analizar_imagen<br/>LLM con visión]
    A --> T4[validar_consistencia]
    A --> T5[resolver_problema]
    T4 -->|no aprueba · máx. 3 intentos| T2
    A --> S[(Traza de decisiones<br/>+ clasificación final)]
```

| Tool | Qué hace |
|---|---|
| `planificar_secuencia` | Divide el tema en 5 partes y define qué debe verse en cada imagen |
| `generar_imagen_flux` | Un LLM escribe el prompt y FLUX.1-schnell genera la imagen; si la anterior fue rechazada, incorpora la corrección |
| `analizar_imagen` | Un LLM con visión describe qué elementos matemáticos aparecen realmente |
| `validar_consistencia` | Aplica **reglas fijas** sobre el análisis y responde *regenerar* (con la corrección) o *continuar* |
| `resolver_problema` | Con las 5 imágenes finales, da el diagnóstico, clasifica cada imagen y recomienda cómo usarla |

## Decisiones de diseño
- **Separar quién genera de quién evalúa**: el modelo que juzga la imagen es distinto del que la produce, para no aprobar sus propios errores.
- **La decisión de regenerar es determinística**: la toman reglas fijas, no un LLM, para que el criterio sea predecible y auditable.
- **Salida estructurada** con esquemas `pydantic`: cada análisis devuelve campos verificables, no texto libre.
- **Ciclo de corrección acotado**: hasta 3 intentos por imagen; el análisis de cada intento alimenta el prompt del siguiente.
- **Trazabilidad completa**: cada decisión del agente, llamada a tool y respuesta de los LLMs queda registrada con marca de tiempo.
- **Clasificación final para el docente**: *lista para usar*, *usar con aclaración* o *no recomendada*, con su justificación.

## Resultado del caso de estudio
Tema: la derivada para grado once, con situaciones de Colombia (metrocable, tanque de agua, vehículo, río, recipiente).

- Se generaron **15 imágenes** (3 intentos × 5 partes): [`salida/intentos/`](salida/intentos/).
- **Ninguna imagen final fue aprobada.** El agente detectó en cada caso qué faltaba (la recta secante, el triángulo de pendiente, la recta tangente, la gráfica de la derivada) y las clasificó como *no recomendadas*, sugiriendo al docente complementarlas en el tablero.

Esto es justamente lo que se buscaba de la capa de evaluación: **los generadores actuales todavía no dibujan con precisión los elementos matemáticos, y el agente lo reconoce en lugar de entregar material incorrecto como si fuera bueno.**

## Limitaciones y próximos pasos
- El cuello de botella es el generador de imágenes. Un camino más confiable es **híbrido**: generar la escena con IA y **dibujar el diagrama con código** (matplotlib), componiendo ambos.
- Depende de APIs externas con límites de uso gratuito (Gemini, Groq, Hugging Face Spaces).
- La evaluación la hace un LLM; convendría contrastarla con la revisión de docentes reales.

## Mi aporte
Participé en **todos los componentes** del proyecto.

## Equipo
| Integrante | GitHub |
|---|---|
| Luisa María Rendón Grajales | — |
| Jerónimo Hoyos Botero | [@JeroHoyos](https://github.com/JeroHoyos) |
| Rafael Junior Flórez Rivera | [@Jflorez29-r](https://github.com/Jflorez29-r) |

## Stack
Python 3 · `langchain` · `langgraph` · `langchain-google-genai` (Gemini) · `langchain-groq` · `gradio_client` (FLUX.1-schnell en Hugging Face Spaces) · `pydantic` · `pandas`

## Cómo ejecutar
1. Copiar `.env.example` a `.env` y completar `GOOGLE_API_KEY`, `GROQ_API_KEY` y `HF_TOKEN`.
2. Abrir el notebook y ejecutar todas las celdas (la primera instala las dependencias).

<sub>Desarrollado en el curso Introducción a la Inteligencia Artificial · Universidad Nacional de Colombia, Sede Medellín · 2026.</sub>
