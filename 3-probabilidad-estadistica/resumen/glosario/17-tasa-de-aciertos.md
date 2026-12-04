---
aliases: ["Tasa de aciertos"]
categoria: "Métricas de clasificación"
---
# Tasa de aciertos

**Categoría:** Métricas de clasificación

## Definición

Proporción de predicciones correctas sobre el total de predicciones: ([[resumen/glosario/23-verdadero-positivo|VP]] + [[resumen/glosario/26-verdadero-negativo|VN]]) / ([[resumen/glosario/23-verdadero-positivo|VP]] + [[resumen/glosario/24-falso-positivo|FP]] + [[resumen/glosario/26-verdadero-negativo|VN]] + [[resumen/glosario/25-falso-negativo|FN]]). Sólo es informativa cuando las clases están balanceadas.

## Fórmula

$$
\text{Tasa de aciertos} = \frac{VP + VN}{VP + FP + VN + FN}
$$

## Ejemplo

Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40, [[resumen/glosario/24-falso-positivo|FP]] = 10, [[resumen/glosario/25-falso-negativo|FN]] = 5 y [[resumen/glosario/26-verdadero-negativo|VN]] = 45: $\frac{85}{100} = 0.85$. En el caso 4×4 del resumen, 58 aciertos de 80 dan 0.725, el mismo valor que el [[resumen/glosario/29-micro-f1-score|Micro F1]].

## Cuándo usar

Como resumen rápido cuando las clases tienen tamaños parecidos.

## Cuándo no usar

Con clases desbalanceadas: un modelo que siempre predice la clase mayoritaria puede tener una tasa de aciertos alta sin detectar ningún caso de la clase rara.

## Ver también

- [[resumen/glosario/16-precision|Precisión]]
- [[resumen/glosario/29-micro-f1-score|Micro F1 Score]]
- [[resumen/glosario/18-sensibilidad|Sensibilidad]]
- [[resumen/glosario/19-especificidad|Especificidad]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
