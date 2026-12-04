---
aliases: ["Error cuadrático medio (MSE)"]
categoria: "Modelos de machine learning"
---
# Error cuadrático medio (MSE)

**Categoría:** Modelos de machine learning

## Definición

Media de (y − ŷ)².

## Fórmula

$$
\text{MSE} = \frac{1}{m}\sum_{i=1}^{m} (y_i - \hat y_i)^2
$$

## Cómo se lee

La media de los errores al cuadrado. Es lo que minimiza la regresión por mínimos cuadrados.

## Ejemplo

Residuos $(0, 0.05, -0.1, 0.05)$: MSE $= 0.00375$.

## Cuándo usar

Cuando los errores grandes deben pesar mucho más que los pequeños.

## Cuándo no usar

Con valores atípicos, o para comunicar el error: está en unidades al cuadrado.

## Ver también

- [[resumen/glosario/15-raiz-del-error-cuadratico-medio|Raíz del error cuadrático medio (RMSE)]]
- [[resumen/glosario/13-error-absoluto-medio|Error absoluto medio (MAE)]]

## Aparece en

- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
