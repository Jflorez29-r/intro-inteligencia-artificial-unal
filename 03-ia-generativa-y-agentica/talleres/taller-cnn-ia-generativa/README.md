<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller · Redes convolucionales e IA generativa

**Corte 3 · IA Generativa y Agéntica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Recorrer el paso de la visión por computador con CNN a los modelos generativos de lenguaje: desde filtros de convolución hasta auto-atención, generación con GPT-2 y consumo de LLMs vía API.

## Contenido
[`taller_cnn_ia_generativa_unificado.ipynb`](taller_cnn_ia_generativa_unificado.ipynb) reúne los 6 puntos ejecutados; [`puntos/`](puntos/) contiene cada punto por separado.

| Punto | Tema | Qué se hizo |
|---|---|---|
| 1 | CNN · Fashion-MNIST | Clasificación de prendas con una CNN en Keras |
| 2 | Filtros y pooling · CIFAR-10 | Visualización de filtros y mapas de activación; experimentos comparando MaxPooling y AveragePooling |
| 3 | Data augmentation · Oxford Flowers 102 | Clasificación de flores y efecto del aumento de datos sobre el sobreajuste |
| 4 | Auto-atención | Implementación del mecanismo *scaled dot-product attention* desde cero |
| 5 | GPT-2 en español | Generación de texto y efecto de temperatura, *top-k* y *top-p* |
| 6 | APIs de LLMs | Gemini vs Groq: generador de ideas para un blog y **extractor de datos estructurados en JSON**, comparando calidad y latencia |

## Stack
Python 3 · `tensorflow` / `keras` · `tensorflow-datasets` · `transformers` · `google-genai` · `groq` · `pandas` · `matplotlib`

## Cómo ejecutar
Pensado para **Google Colab con GPU**. El punto 6 requiere claves propias:
```bash
export GOOGLE_API_KEY=...   # Gemini
export GROQ_API_KEY=...     # Groq
```

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
