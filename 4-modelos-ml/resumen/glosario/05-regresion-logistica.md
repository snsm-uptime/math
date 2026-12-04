---
aliases: ["Regresión logística"]
categoria: "Modelos de machine learning"
---
# Regresión logística

**Categoría:** Modelos de machine learning

## Definición

Modelo para clasificación binaria que estima p(x) = 1 / (1 + e^−(β0 + β1·x)) y se entrena con coste de entropía cruzada.

## Fórmula

$$
p(x) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x)}}
$$

## Cómo se lee

La sigmoide convierte la puntuación lineal $\beta_0 + \beta_1 x$ en una probabilidad entre 0 y 1. Se entrena minimizando la log-loss.

## Ejemplo

Con $z = -0.592$, $p = 0.356$: con umbral 0.5 predice la clase 0.

## Cuándo usar

Clasificación binaria cuando interesa la probabilidad además de la clase.

## Cuándo no usar

Fronteras claramente curvas, salvo que se añadan variables transformadas.

## Ver también

- [[resumen/glosario/06-descenso-de-gradiente|Descenso de gradiente]]
- [[resumen/glosario/21-curva-roc|Curva ROC]]
- [[resumen/glosario/22-auc|AUC]]

## Aparece en

- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/03-regresion-logistica/03-regresion-logistica|03 Regresión logística]]
- [[resumen/07-eleccion-de-modelo/07-eleccion-de-modelo|07 Elección de modelo]]
