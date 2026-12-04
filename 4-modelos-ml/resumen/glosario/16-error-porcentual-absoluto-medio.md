---
aliases: ["Error porcentual absoluto medio (MAPE)"]
categoria: "Modelos de machine learning"
---
# Error porcentual absoluto medio (MAPE)

**Categoría:** Modelos de machine learning

## Definición

100/m · Σ |(y − ŷ)/y|. Mide el error relativo.

## Fórmula

$$
\text{MAPE} = \frac{100}{m}\sum_{i=1}^{m} \left\lvert \frac{y_i - \hat y_i}{y_i} \right\rvert
$$

## Cómo se lee

El error medio en proporción al valor real, en porcentaje.

## Ejemplo

Con los datos del apunte: MAPE $\approx 0.90\,\%$.

## Cuándo usar

Cuando importa el error relativo o $y$ varía en órdenes de magnitud.

## Cuándo no usar

Si algún $y_i$ vale 0 o está cerca de 0.

## Ver también

- [[resumen/glosario/13-error-absoluto-medio|Error absoluto medio (MAE)]]

## Aparece en

- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
