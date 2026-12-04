---
aliases: ["Falso negativo", "FN"]
categoria: "Clasificación"
---
# Falso negativo (FN)

**Categoría:** Clasificación · **Símbolo:** FN

## Definición

Caso positivo que el modelo predice como negativo.

## Ejemplo

En el caso de referencia, FN = 5: cinco positivos reales que el modelo no detectó. Ejemplo típico: un enfermo que la prueba da por sano.

## Cuándo usar

Entra en la [[resumen/glosario/18-sensibilidad|sensibilidad]]. Cuando es grave, se prioriza la [[resumen/glosario/18-sensibilidad|sensibilidad]] ([[resumen/glosario/30-f-beta-score|Fβ]] con β > 1).

> **Nota.** No confundir la tasa de falsos negativos, $FN/(FN + VP) = 1 - \text{Sensibilidad}$, con la [[resumen/glosario/19-especificidad|especificidad]].

## Ver también

- [[resumen/glosario/22-matriz-de-confusion|Matriz de confusión]]
- [[resumen/glosario/24-falso-positivo|Falso positivo (FP)]]
- [[resumen/glosario/18-sensibilidad|Sensibilidad]]
- [[resumen/glosario/19-especificidad|Especificidad]]

## Aparece en

- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
