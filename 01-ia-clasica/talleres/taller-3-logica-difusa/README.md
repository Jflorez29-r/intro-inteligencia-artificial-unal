<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller 3 · Lógica Difusa

**Corte 1 · IA Clásica** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Aplicar operaciones sobre conjuntos difusos y construir sistemas de inferencia tipo **Mamdani**, primero a mano (Excel) y luego en Python con `scikit-fuzzy`.

## Contenido

| Punto | Tema | Archivo |
|---|---|---|
| 1 | Operaciones sobre conjuntos difusos: complemento estándar y de Yager, T-normas (mínimo, producto) y T-conormas (máximo, suma algebraica), con gráficas comparativas | [`taller_3_logica_difusa.ipynb`](taller_3_logica_difusa.ipynb) |
| 2 | Inferencia Mamdani paso a paso (problema del restaurante y la propina): fuzzificación, evaluación de reglas, agregación y defuzzificación por centroide | [`punto_2.xlsx`](punto_2.xlsx) + notebook |
| 3 | Sistema difuso en Python (cafetería gourmet): variables lingüísticas, modificadores (*muy*, *algo*), reglas y análisis del efecto de agregar una regla nueva | [`taller_3_logica_difusa.ipynb`](taller_3_logica_difusa.ipynb) |

## Stack
Python 3 · `scikit-fuzzy` · `numpy` · `matplotlib` · `openpyxl` · Excel

## Cómo ejecutar
```bash
pip install scikit-fuzzy numpy matplotlib openpyxl
jupyter notebook taller_3_logica_difusa.ipynb
```

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
