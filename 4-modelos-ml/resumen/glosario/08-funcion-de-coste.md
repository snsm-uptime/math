---
aliases: ["Función de coste"]
categoria: "Modelos de machine learning"
---
# Función de coste

**Categoría:** Modelos de machine learning

## Definición

Función que mide el error del modelo y que el entrenamiento busca minimizar.

## Fórmula

Regresión lineal: $J(\beta) = \sum_i (y_i - \hat y_i)^2$. Regresión logística: $J(\beta) = -\frac{1}{m}\sum_i \bigl[y_i \log p_i + (1 - y_i)\log(1 - p_i)\bigr]$.

## Cómo se lee

Un único número que mide cuánto se equivoca el modelo. Entrenar es minimizarlo.

## Ejemplo

Un clasificador que responde 0.5 a todo tiene log-loss $\ln 2 \approx 0.693$.

## Cuándo usar

Para entrenar. La regularización le suma un término de penalización.

## Cuándo no usar

Como métrica final para negocio: elige una métrica interpretable (RMSE, tasa de aciertos, AUC).

## Ver también

- [[resumen/glosario/06-descenso-de-gradiente|Descenso de gradiente]]
- [[resumen/glosario/11-regularizacion-l1|Regularización L1 (Lasso)]]
- [[resumen/glosario/12-regularizacion-l2|Regularización L2 (Ridge)]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
- [[resumen/03-regresion-logistica/03-regresion-logistica|03 Regresión logística]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
