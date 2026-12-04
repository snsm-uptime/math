---
aliases: ["Sobreajuste"]
categoria: "Modelos de machine learning"
---
# Sobreajuste

**Categoría:** Modelos de machine learning

## Definición

Situación en la que el modelo memoriza el ruido de los datos de entrenamiento: sesgo bajo, varianza alta y mal desempeño en datos nuevos.

## Fórmula

No tiene fórmula propia. Se detecta por la diferencia entre la métrica de entrenamiento (alta) y la de validación (baja).

## Cómo se lee

El modelo memoriza los ejercicios resueltos en lugar de entender el concepto.

## Ejemplo

Polinomio de grado 2 en *diabetes*: $R^2$ de entrenamiento ≈ 0.61 y de test ≈ 0.41.

## Cuándo usar

Este diagnóstico, antes de entregar cualquier modelo.

## Cuándo no usar

No lo confundas con un problema difícil: si entrenamiento y validación son bajos, es [[resumen/glosario/10-infraajuste|infraajuste]].

## Ver también

- [[resumen/glosario/10-infraajuste|Infraajuste]]
- [[resumen/glosario/19-validacion-cruzada-k-fold|Validación cruzada k-fold]]
- [[resumen/glosario/12-regularizacion-l2|Regularización L2 (Ridge)]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
- [[resumen/04-arboles-de-decision/04-arboles-de-decision|04 Árboles de decisión]]
- [[resumen/06-svm/06-svm|06 Máquinas de vectores de soporte]]
- [[resumen/07-eleccion-de-modelo/07-eleccion-de-modelo|07 Elección de modelo]]
- [[resumen/09-discrepancias/09-discrepancias|09 Discrepancias del material]]
- [[resumen/10-comprobacion-final/10-comprobacion-final|10 Comprobación final]]
