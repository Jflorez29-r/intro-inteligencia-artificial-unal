<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller 7 · Aprendizaje no supervisado y métricas

**Corte 2 · Machine Learning** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Evaluar clasificadores más allá del accuracy y aplicar dos algoritmos de agrupamiento (K-Means y DBSCAN), entendiendo cómo sus hiperparámetros cambian los clusters.

## Contenido
[`taller_7_integrado.ipynb`](taller_7_integrado.ipynb) reúne las tres partes; también están los notebooks individuales.

| Parte | Notebook | Qué se hizo |
|---|---|---|
| 1 · Métricas | [`metricas.ipynb`](metricas.ipynb) | Accuracy, precision, recall, F1, curvas **ROC** y **Precision-Recall**, análisis de un modelo con precisión 0.95 y recall 0.40, matriz de confusión 3×3 |
| 2 · K-Means | [`k_means.ipynb`](k_means.ipynb) · [`k_means_manual.xlsx`](k_means_manual.xlsx) | Actualización de centroides a mano en Excel; selección de *k* por método del codo y por silhouette |
| 3 · DBSCAN | [`dbscan.ipynb`](dbscan.ipynb) | Variación de `eps` y de la métrica de distancia; detección de ruido |

## Resultados
| Métrica | Valor |
|---|---|
| Clasificador (accuracy / precision / recall / F1) | 0.83 / 0.78 / 0.89 / 0.83 |
| ROC-AUC / AUC-PR | 0.90 / 0.85 |
| Matriz 3×3 (accuracy / macro-F1) | 0.683 / 0.684 |
| K-Means: *k* por silhouette vs codo | 3 vs 4 |
| DBSCAN: mejor `eps` (silhouette) | 0.5 (0.866) |

## Stack
Python 3 · `scikit-learn` · `pandas` · `numpy` · `matplotlib` · `seaborn` · Excel

## Cómo ejecutar
```bash
pip install scikit-learn pandas numpy matplotlib seaborn
jupyter notebook taller_7_integrado.ipynb
```

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
