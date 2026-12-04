---
aliases: ["Raíz del error cuadrático medio (RMSE)"]
categoria: "Modelos de machine learning"
---
# Raíz del error cuadrático medio (RMSE)

**Categoría:** Modelos de machine learning

## Definición

Raíz cuadrada del MSE. Conserva las unidades de y.

## Fórmula

$$
\text{RMSE} = \sqrt{\frac{1}{m}\sum_{i=1}^{m} (y_i - \hat y_i)^2}
$$

## Cómo se lee

La raíz del MSE: el error típico en las unidades de $y$.

## Ejemplo

MSE $= 0.00375$: RMSE $\approx 0.061$.

## Cuándo usar

Para comunicar el error en las unidades de la variable.

## Cuándo no usar

Con valores atípicos: hereda la sensibilidad del MSE.

## Ver también

- [[resumen/glosario/14-error-cuadratico-medio|Error cuadrático medio (MSE)]]

## Aparece en

- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
