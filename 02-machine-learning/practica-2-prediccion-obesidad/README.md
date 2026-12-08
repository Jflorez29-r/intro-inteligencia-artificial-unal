<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Práctica 2 · Predicción de niveles de obesidad

**Corte 2 · Machine Learning** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín) · Grupo 1 · Equipo 5

Clasificación de 7 niveles de obesidad a partir de hábitos alimenticios y condición física, y agrupamiento de los mismos registros para ver si los clusters recuperan las clases. El diseño es experimental: **8 casos** que combinan escalado, inyección de outliers y balanceo, evaluados con **4 modelos supervisados** y **2 no supervisados**.

📄 [Informe técnico](informe.pdf) · 🎥 [Video pitch](https://youtu.be/tutQMbrMO-I) · 📓 [Notebook](practica_2_prediccion_obesidad.ipynb)

## Datos
- Fuente: [Kaggle Playground Series S4E2](https://www.kaggle.com/competitions/playground-series-s4e2/data) (`datos.csv`, 20 758 registros).
- Subconjunto estratificado de **5 150 registros**, 16 variables (8 numéricas, 8 categóricas), objetivo `NObeyesdad` con 7 clases.

## Pipeline
```mermaid
flowchart LR
    A[datos.csv] --> B[Muestreo estratificado<br/>N=5150, semilla 71]
    B --> C[Split 70/15/15]
    C --> D[Preprocesamiento<br/>One-Hot · Ordinal · StandardScaler]
    D --> E[Outliers Z-score<br/>inyección 5%]
    E --> F[Balanceo SMOTENC]
    F --> G[Árbol · KNN · SVM · Red neuronal]
    D --> H[K-Means · DBSCAN + PCA]
```
Todo el preprocesamiento se ajusta **solo con el conjunto de entrenamiento** para evitar fuga de datos. La sección final del notebook verifica automáticamente que las cifras coincidan con las del informe.

## Resultados (conjunto de prueba, promedio macro)
| Modelo | F1 máximo |
|---|---|
| Árbol de decisión | 0.846 |
| KNN | 0.781 |
| SVM (RBF) | 0.832 |
| **Red neuronal** | **0.873** (ROC-AUC 0.988 · AUC-PR 0.948) |

- El **balanceo con SMOTENC** fue el factor que más mejoró a todos los modelos supervisados.
- En no supervisado, K-Means sin escalar alcanza silhouette 0.650, pero cae a 0.139 al escalar: una silhouette alta no implica que los clusters correspondan a las clases (el ARI es bajo en ambos casos). El análisis completo está en el informe.

## Stack
Python 3 · `pandas` · `scikit-learn` · `imbalanced-learn` · `tensorflow` / `keras` · `matplotlib` · `seaborn`

## Cómo ejecutar
```bash
pip install pandas numpy scikit-learn imbalanced-learn tensorflow matplotlib seaborn
jupyter notebook practica_2_prediccion_obesidad.ipynb
```

## Mi aporte
- **Componente de aprendizaje no supervisado completo**: K-Means (selección de *k* por codo y silhouette), DBSCAN (MinPts y ε), proyección en 2D con PCA, perfil de los clusters, asignación de los registros de prueba y comparación con las clases reales mediante ARI.

## Equipo
| Integrante | GitHub |
|---|---|
| Luisa María Rendón Grajales | — |
| Jerónimo Hoyos Botero | [@JeroHoyos](https://github.com/JeroHoyos) |
| Rafael Junior Flórez Rivera | [@Jflorez29-r](https://github.com/Jflorez29-r) |
