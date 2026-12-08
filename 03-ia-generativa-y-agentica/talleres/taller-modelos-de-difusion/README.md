<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller · Modelos de difusión y transformers multimodales

**Corte 3 · IA Generativa y Agéntica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Generar y editar imágenes con modelos de difusión y entender los bloques que los hacen funcionar: condicionamiento por texto, cross-attention, normalización adaptativa y arquitecturas recientes tipo MM-DiT.

## Contenido
[`taller_modelos_de_difusion.ipynb`](taller_modelos_de_difusion.ipynb) (~30 MB, incluye todas las imágenes generadas).

| Sección | Tema |
|---|---|
| 1 | Texto → imagen con Stable Diffusion |
| 2 | Experimentos con parámetros (`guidance_scale`, pasos de inferencia, semilla) |
| 3 | Cross-attention: control de la composición (tres objetos en posiciones definidas) |
| 4 | AdaLN-Zero: implementación de la red de modulación |
| 5 | Latent Perceptual Loss: pérdida perceptual con CLIP |
| 6 | Image-to-Image con una imagen propia |
| 7 | Evaluación y ejercicios integradores (prompt engineering, pipeline completo) |
| 8 | Arquitecturas híbridas: bloque MM-DiT, Rectified Flow, CLIP vs T5-XXL |

Cada sección incluye un mini-ejercicio propio y las respuestas a las preguntas de reflexión.

## Stack
Python 3 · `torch` · `diffusers` · `transformers` · `huggingface_hub` · `torchvision` · `Pillow`

## Cómo ejecutar
Requiere **GPU** (Google Colab T4 o superior) y un token de Hugging Face (`HF_TOKEN`) para descargar los modelos.

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
