---
aliases: ["Curva ROC"]
categoria: "Modelos de machine learning"
---
# Curva ROC

**Categoría:** Modelos de machine learning

## Definición

Curva de la tasa de verdaderos positivos frente a la tasa de falsos positivos al variar el umbral de decisión.

## Fórmula

Un punto por umbral: $\bigl(\text{FPR}, \text{TPR}\bigr) = \Bigl(\frac{\text{FP}}{\text{FP} + \text{VN}}, \frac{\text{VP}}{\text{VP} + \text{FN}}\Bigr)$.

## Cómo se lee

Al bajar el umbral, el modelo marca más positivos: sube la tasa de verdaderos positivos y también la de falsos positivos.

## Ejemplo

El modelo ideal pasa por $(0, 1)$; la diagonal es un clasificador al azar.

## Cuándo usar

Para ver el compromiso entre detectar positivos y generar falsas alarmas en todos los umbrales.

## Cuándo no usar

Para fijar el umbral: hace falta el coste de cada error.

## Ver también

- [[resumen/glosario/22-auc|AUC]]
- [[resumen/glosario/05-regresion-logistica|Regresión logística]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/03-regresion-logistica/03-regresion-logistica|03 Regresión logística]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
