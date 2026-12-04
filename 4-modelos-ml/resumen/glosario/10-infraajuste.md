---
aliases: ["Infraajuste"]
categoria: "Modelos de machine learning"
---
# Infraajuste

**Categoría:** Modelos de machine learning

## Definición

Situación en la que el modelo es demasiado simple para capturar el patrón: sesgo alto, varianza baja y mal desempeño tanto en entrenamiento como en datos nuevos.

## Fórmula

No tiene fórmula propia. Se detecta porque la métrica es baja tanto en entrenamiento como en validación.

## Cómo se lee

El modelo es demasiado simple para captar el patrón: sesgo alto, varianza baja.

## Ejemplo

Regresión de grado 1 sobre datos curvos; árbol de profundidad 1 en *breast cancer* (tasa de aciertos ≈ 0.90).

## Cuándo usar

Este diagnóstico cuando más datos no mejoran la curva de aprendizaje.

## Cuándo no usar

No lo corrijas con más datos: hace falta un modelo más expresivo o menos regularización.

## Ver también

- [[resumen/glosario/09-sobreajuste|Sobreajuste]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
- [[resumen/04-arboles-de-decision/04-arboles-de-decision|04 Árboles de decisión]]
- [[resumen/06-svm/06-svm|06 Máquinas de vectores de soporte]]
- [[resumen/09-discrepancias/09-discrepancias|09 Discrepancias del material]]
