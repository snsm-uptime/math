---
aliases: ["Máquina de vectores de soporte (SVM)"]
categoria: "Modelos de machine learning"
---
# Máquina de vectores de soporte (SVM)

**Categoría:** Modelos de machine learning

## Definición

Clasificador que maximiza el margen entre clases. El margen es la distancia entre el hiperplano y los vectores de soporte, los puntos que lo delimitan.

## Fórmula

$$
\min_{\mathbf{w},\, b} \; \frac{1}{2}\lVert \mathbf{w} \rVert^2 \quad \text{s.a.} \quad y_i\,(\mathbf{w}^\top \mathbf{x}_i + b) \ge 1
$$

## Cómo se lee

Busca el hiperplano $\mathbf{w}^\top \mathbf{x} + b = 0$ con el mayor margen, $2/\lVert \mathbf{w} \rVert$, dejando cada punto en su lado.

## Ejemplo

Con $\lVert \mathbf{w} \rVert = 4$, el margen mide 0.5.

## Cuándo usar

Separación casi lineal (kernel lineal) o fronteras curvas (kernel RBF) en datasets pequeños o medianos.

## Cuándo no usar

Con datasets muy grandes, o sin estandarizar las variables.

## Ver también

- [[resumen/glosario/09-sobreajuste|Sobreajuste]]

## Aparece en

- [[resumen/06-svm/06-svm|06 Máquinas de vectores de soporte]]
