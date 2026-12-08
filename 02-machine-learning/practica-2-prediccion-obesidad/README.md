<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Predicción de riesgo de obesidad a partir de hábitos

Modelo que clasifica a una persona en **7 niveles de peso** (de peso insuficiente a obesidad tipo III) usando sus hábitos de alimentación, actividad física y transporte, y un análisis de segmentación que busca **perfiles de hábitos** sin usar la etiqueta.

📄 [Informe técnico](informe.pdf) · 🎥 [Video pitch](https://youtu.be/tutQMbrMO-I) · 📓 [Notebook](practica_2_prediccion_obesidad.ipynb)

## El problema
La obesidad se puede prevenir mucho antes de que aparezca, y los hábitos que la anticipan (comer entre comidas, poca actividad física, consumo de alcohol, tipo de transporte) se pueden preguntar en una encuesta corta. Un modelo así serviría para **tamizaje temprano**: priorizar a quién hacerle seguimiento antes de que el problema sea clínico.

## Datos
- [Kaggle Playground Series S4E2](https://www.kaggle.com/competitions/playground-series-s4e2/data) (`datos.csv`, 20 758 registros).
- Subconjunto estratificado de **5 150 registros**, 16 variables (8 numéricas, 8 categóricas), objetivo `NObeyesdad` con 7 clases.

## Enfoque
En lugar de entrenar un modelo y reportar un número, se diseñó un **experimento controlado**: 8 escenarios que combinan escalado, inyección de outliers y balanceo de clases, evaluados con 4 modelos supervisados y 2 de agrupamiento. Así se puede medir **qué decisión de preprocesamiento pesa realmente**.

```mermaid
flowchart LR
    A[datos.csv] --> B[Muestreo estratificado<br/>N=5150, semilla 71]
    B --> C[Split 70/15/15]
    C --> D[One-Hot · Ordinal · StandardScaler]
    D --> E[Outliers Z-score<br/>inyección 5%]
    E --> F[Balanceo SMOTENC]
    F --> G[Árbol · KNN · SVM · Red neuronal]
    D --> H[K-Means · DBSCAN · PCA]
```

## Decisiones de diseño
- **Sin fuga de datos**: todo el preprocesamiento (codificación, escalado, detección de outliers, SMOTENC) se ajusta **solo con el conjunto de entrenamiento**.
- **SMOTENC** en vez de SMOTE, porque genera muestras sintéticas respetando las variables categóricas.
- **Reproducibilidad verificable**: semillas fijas y una celda final que recalcula 12 cifras del informe y comprueba que coincidan (todas coinciden).
- **Validación externa del agrupamiento**: además de la silhouette (calidad interna), se mide el ARI contra las clases reales para saber si los clusters significan algo.

## Resultados (conjunto de prueba, promedio macro)
| Modelo | F1 máximo |
|---|---|
| **Red neuronal** | **0.873** (ROC-AUC 0.988 · AUC-PR 0.948) |
| Árbol de decisión | 0.846 |
| SVM (RBF) | 0.832 |
| KNN | 0.781 |

- **El balanceo pesó más que la elección del modelo**: en el mismo escenario, SMOTENC lleva el árbol de F1 0.707 a 0.846 y KNN de 0.662 a 0.781.
- **Una silhouette alta no es una buena segmentación**: K-Means sin escalar logra 0.650, pero cae a 0.139 al escalar, y el ARI frente a las clases reales es bajo en ambos casos.

## Limitaciones y próximos pasos
- Los datos de Kaggle Playground son **sintéticos** (generados a partir de un dataset real); un uso real exigiría validar con datos clínicos.
- El nivel de peso se deriva en gran parte de la altura y el peso; para tamizaje por hábitos convendría evaluar el modelo **sin esas variables**.
- El trabajo vive en un notebook; el siguiente paso sería un pipeline con scripts, datos versionados y seguimiento de experimentos.

## Mi aporte
- **Componente de aprendizaje no supervisado completo**: K-Means (selección de *k* por codo y silhouette), DBSCAN (MinPts y ε), proyección en 2D con PCA, perfil de los clusters, asignación de los registros de prueba y comparación con las clases reales mediante ARI.

## Equipo
| Integrante | GitHub |
|---|---|
| Luisa María Rendón Grajales | — |
| Jerónimo Hoyos Botero | [@JeroHoyos](https://github.com/JeroHoyos) |
| Rafael Junior Flórez Rivera | [@Jflorez29-r](https://github.com/Jflorez29-r) |

## Stack
Python 3 · `pandas` · `scikit-learn` · `imbalanced-learn` · `tensorflow` / `keras` · `matplotlib` · `seaborn`

```bash
pip install pandas numpy scikit-learn imbalanced-learn tensorflow matplotlib seaborn
jupyter notebook practica_2_prediccion_obesidad.ipynb
```

<sub>Desarrollado en el curso Introducción a la Inteligencia Artificial · Universidad Nacional de Colombia, Sede Medellín · 2026.</sub>
