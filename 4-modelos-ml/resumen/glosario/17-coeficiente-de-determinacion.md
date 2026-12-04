---
aliases: ["Coeficiente de determinación (R²)"]
categoria: "Modelos de machine learning"
---
# Coeficiente de determinación (R²)

**Categoría:** Modelos de machine learning

## Definición

Proporción de la varianza de y que explica el modelo.

## Fórmula

$$
R^2 = 1 - \frac{\sum_i (y_i - \hat y_i)^2}{\sum_i (y_i - \bar y)^2}
$$

## Cómo se lee

Uno menos el error del modelo dividido por el error de predecir siempre la media. Vale 1 con ajuste perfecto, 0 si equivale a la media y puede ser negativo.

## Ejemplo

Con los datos del apunte: $R^2 \approx 0.999$. En *diabetes*, la regresión lineal da $R^2 \approx 0.48$ en test.

## Cuándo usar

Para comparar el modelo con la referencia de predecir la media.

## Cuándo no usar

Medido solo en entrenamiento: un $R^2$ alto no garantiza que el modelo generalice.

## Ver también

- [[resumen/glosario/04-regresion-lineal|Regresión lineal]]
- [[resumen/glosario/19-validacion-cruzada-k-fold|Validación cruzada k-fold]]

## Aparece en

- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
