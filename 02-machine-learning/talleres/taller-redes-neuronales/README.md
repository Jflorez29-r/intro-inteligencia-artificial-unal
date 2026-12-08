<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/1/1e/UNAL_Logosimbolo.svg" width="110" alt="Universidad Nacional de Colombia">
</p>

# Taller · Redes neuronales

**Corte 2 · Machine Learning** — Introducción a la Inteligencia Artificial, Universidad Nacional de Colombia (Sede Medellín)

## Objetivo
Entender una red neuronal desde sus componentes (perceptrón, forward pass, función de pérdida) hasta su entrenamiento práctico: regularización, clasificación multiclase y elección del optimizador.

## Contenido
[`taller_redes_neuronales_integrado.ipynb`](taller_redes_neuronales_integrado.ipynb) reúne todo; la carpeta [`puntos/`](puntos/) contiene los notebooks por punto.

| Punto | Tema | Qué se hizo |
|---|---|---|
| 1 | Perceptrón | Compuertas OR y XOR; por qué XOR no es linealmente separable |
| 2 | Forward pass y log-loss | Cálculo a mano para *x = (1, 2)* y verificación en Python (Binary Cross-Entropy) |
| 3 | Ajuste y regularización | Datos grandes vs pequeños, ruido en etiquetas, **L1/L2**, **Dropout** y **Early stopping**, comparados en el conjunto de prueba |
| 4 | Multiclase | Iris (pétalos) con 5 neuronas ReLU → 3 softmax; interpretación de probabilidades y frontera de decisión ReLU vs lineal |
| 5 | Optimizadores | MNIST: Adam vs SGD (curvas de pérdida) y **Grid Search** de hiperparámetros |

## Stack
Python 3 · `tensorflow` / `keras` · `scikit-learn` · `numpy` · `matplotlib` · `seaborn`

## Cómo ejecutar
```bash
pip install tensorflow scikit-learn numpy matplotlib seaborn
jupyter notebook taller_redes_neuronales_integrado.ipynb
```

## Autor
**Rafael Junior Flórez Rivera** · [@Jflorez29-r](https://github.com/Jflorez29-r)
