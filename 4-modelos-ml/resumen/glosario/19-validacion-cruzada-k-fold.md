---
aliases: ["Validación cruzada k-fold"]
categoria: "Modelos de machine learning"
---
# Validación cruzada k-fold

**Categoría:** Modelos de machine learning

## Definición

Promedio de k métricas obtenidas al entrenar con k − 1 particiones y validar con la restante.

## Fórmula

$$
\text{CV}_k = \frac{1}{k}\sum_{i=1}^{k} m_i
$$

## Cómo se lee

La media de las $k$ métricas obtenidas al validar con cada pliegue tras entrenar con los otros $k - 1$.

## Ejemplo

En *diabetes*, con $k = 5$: $R^2 \approx 0.48 \pm 0.05$.

## Cuándo usar

Para estimar el rendimiento con datos no vistos y elegir hiperparámetros (`max_depth`, $\lambda$, $C$, $\gamma$).

## Cuándo no usar

Con datos ordenados sin barajar, o con clases desbalanceadas sin estratificar.

## Ver también

- [[resumen/glosario/09-sobreajuste|Sobreajuste]]
- [[resumen/glosario/17-coeficiente-de-determinacion|Coeficiente de determinación (R²)]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
