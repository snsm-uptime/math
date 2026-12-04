---
aliases: ["Regresión lineal"]
categoria: "Modelos de machine learning"
---
# Regresión lineal

**Categoría:** Modelos de machine learning

## Definición

Modelo y = β0 + β1·x que estima los parámetros que minimizan la suma de los cuadrados de los residuos.

## Fórmula

$$
y = \beta_0 + \beta_1 x \qquad J(\beta) = \sum_{i=1}^{m} \bigl(y_i - (\beta_0 + \beta_1 x_i)\bigr)^2
$$

## Cómo se lee

Una recta con intercepto $\beta_0$ y pendiente $\beta_1$, elegida para que la suma de los residuos al cuadrado sea mínima.

## Ejemplo

Con $x = (1, 2, 3, 4)$ e $y = (2, 4, 5.8, 7.9)$: $\hat y = 0.05 + 1.95x$.

## Cuándo usar

Predecir un número cuando la relación es aproximadamente lineal y se quiere interpretar el efecto de cada variable.

## Cuándo no usar

Relaciones curvas, residuos con patrón o clasificación.

## Ver también

- [[resumen/glosario/08-funcion-de-coste|Función de coste]]
- [[resumen/glosario/14-error-cuadratico-medio|Error cuadrático medio (MSE)]]
- [[resumen/glosario/17-coeficiente-de-determinacion|Coeficiente de determinación (R²)]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
- [[resumen/07-eleccion-de-modelo/07-eleccion-de-modelo|07 Elección de modelo]]
