---
aliases: ["Error absoluto medio (MAE)"]
categoria: "Modelos de machine learning"
---
# Error absoluto medio (MAE)

**Categoría:** Modelos de machine learning

## Definición

Media de |y − ŷ|. Penaliza todos los residuos por igual.

## Fórmula

$$
\text{MAE} = \frac{1}{m}\sum_{i=1}^{m} \lvert y_i - \hat y_i \rvert
$$

## Cómo se lee

La media de los errores en valor absoluto.

## Ejemplo

Residuos $(0, 0.05, -0.1, 0.05)$: MAE $= 0.05$.

## Cuándo usar

Con valores atípicos que no deben dominar la evaluación.

## Cuándo no usar

Si los errores grandes son especialmente graves: usa MSE o RMSE.

## Ver también

- [[resumen/glosario/14-error-cuadratico-medio|Error cuadrático medio (MSE)]]
- [[resumen/glosario/15-raiz-del-error-cuadratico-medio|Raíz del error cuadrático medio (RMSE)]]

## Aparece en

- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
