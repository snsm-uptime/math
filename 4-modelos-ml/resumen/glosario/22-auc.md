---
aliases: ["AUC"]
categoria: "Modelos de machine learning"
---
# AUC

**Categoría:** Modelos de machine learning

## Definición

Área bajo la curva ROC. 0.5 equivale a azar y 1 a un clasificador perfecto.

## Fórmula

$$
\text{AUC} = \int_0^1 \text{TPR}\; d(\text{FPR})
$$

## Cómo se lee

El área bajo la curva ROC: 1 es perfecto, 0.5 es azar y menos de 0.5 es peor que el azar.

## Ejemplo

Un modelo con AUC $= 0.45$ probablemente tiene las clases invertidas.

## Cuándo usar

Para comparar modelos de forma global, sin depender del umbral.

## Cuándo no usar

Para elegir el umbral de operación.

## Ver también

- [[resumen/glosario/21-curva-roc|Curva ROC]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/03-regresion-logistica/03-regresion-logistica|03 Regresión logística]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
