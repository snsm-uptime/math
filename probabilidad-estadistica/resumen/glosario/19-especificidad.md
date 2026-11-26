---
aliases: ["Especificidad"]
categoria: "Clasificación"
---
# Especificidad

**Categoría:** Clasificación

## Definición

Proporción de [[resumen/glosario/26-verdadero-negativo|verdaderos negativos]] entre todos los casos realmente negativos: [[resumen/glosario/26-verdadero-negativo|VN]] / ([[resumen/glosario/26-verdadero-negativo|VN]] + [[resumen/glosario/24-falso-positivo|FP]]).

## Fórmula

$$
\text{Especificidad} = \frac{VN}{VN + FP}
$$

## Cómo se lee

De todos los negativos reales, ¿qué fracción identifica correctamente el modelo? Es igual a $1 - \text{FPR}$.

## Ejemplo

Con [[resumen/glosario/26-verdadero-negativo|VN]] = 45 y [[resumen/glosario/24-falso-positivo|FP]] = 10: $\frac{45}{55} \approx 0.818$.

## Cuándo usar

Cuando interesa acertar los casos sanos, por ejemplo para evitar falsas alarmas en un cribado.

## Cuándo no usar

Cuando el foco está en los positivos.

> **Nota.** El apunte etiqueta esta fórmula como *False Negative Rate*, y esa etiqueta es incorrecta: la tasa de [[resumen/glosario/25-falso-negativo|falsos negativos]] es [[resumen/glosario/25-falso-negativo|FN]] / ([[resumen/glosario/25-falso-negativo|FN]] + [[resumen/glosario/23-verdadero-positivo|VP]]) = 1 − [[resumen/glosario/18-sensibilidad|Sensibilidad]].

## Ver también

- [[resumen/glosario/18-sensibilidad|Sensibilidad]]
- [[resumen/glosario/21-valor-predictivo-negativo|Valor predictivo negativo]]
- [[resumen/glosario/24-falso-positivo|Falso positivo (FP)]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]

## Aparece en

- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
