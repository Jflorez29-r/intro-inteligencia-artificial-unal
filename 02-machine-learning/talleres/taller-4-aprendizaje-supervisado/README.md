<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller 4 · Aprendizaje supervisado

**Corte 2 · Machine Learning** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Implementar e interpretar clasificadores clásicos (árboles de decisión, KNN y SVM) sobre datasets reales, y reforzar cada modelo con un cálculo manual.

## Contenido
[`taller_4_consolidado.ipynb`](taller_4_consolidado.ipynb) reúne los 5 puntos; la carpeta [`puntos/`](puntos/) tiene cada punto por separado.

| Punto | Modelo | Qué se hizo | Resultado destacado |
|---|---|---|---|
| 1 | Árbol de decisión binario (CART) | Limpieza de faltantes, codificación, 3 árboles (Gini, entropía, entropía con restricciones), importancia de variables, comparación de hiperparámetros y **cálculo manual del índice de Gini** | Accuracy en prueba ≈ **0.846** |
| 2 | Árbol multiclase | Interpretación de reglas con varias clases, sobreajuste y efecto de `max_depth`; cálculo manual del accuracy por hojas | — |
| 3 | KNN | Búsqueda de *k* con distancia euclidiana y Manhattan, con y sin outliers (IQR), efecto del desbalance; distancias calculadas a mano | Accuracy **0.974** (Manhattan) |
| 4 | SVM | Efecto del kernel y del parámetro *C* sobre la frontera de decisión | — |
| 5 | SVM multiclase | One-vs-Rest vs One-vs-One, sensibilidad a *C* y a clases solapadas | — |

## Stack
Python 3 · `scikit-learn` · `pandas` · `matplotlib` · `seaborn` · `ucimlrepo` · `kagglehub`

## Cómo ejecutar
```bash
pip install scikit-learn pandas matplotlib seaborn ucimlrepo kagglehub
jupyter notebook taller_4_consolidado.ipynb
```
Los datasets se descargan automáticamente desde UCI ML Repository y Kaggle.

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
