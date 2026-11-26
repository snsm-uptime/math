---
aliases: ["Sensibilidad"]
categoria: "Clasificación"
---
# Sensibilidad

**Categoría:** Clasificación

## Definición

Proporción de [[resumen/glosario/23-verdadero-positivo|verdaderos positivos]] entre todos los casos realmente positivos: [[resumen/glosario/23-verdadero-positivo|VP]] / ([[resumen/glosario/23-verdadero-positivo|VP]] + [[resumen/glosario/25-falso-negativo|FN]]).

## Fórmula

$$
\text{Sensibilidad} = \frac{VP}{VP + FN}
$$

## Cómo se lee

De todos los positivos reales, ¿qué fracción detecta el modelo?

## Ejemplo

Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40 y [[resumen/glosario/25-falso-negativo|FN]] = 5: $\frac{40}{45} \approx 0.889$.

## Cuándo usar

Cuando un [[resumen/glosario/25-falso-negativo|falso negativo]] es grave, como en la detección de una enfermedad.

## Cuándo no usar

Cuando los [[resumen/glosario/24-falso-positivo|falsos positivos]] son lo que más cuesta: la sensibilidad no los penaliza.

## Ver también

- [[resumen/glosario/19-especificidad|Especificidad]]
- [[resumen/glosario/16-precision|Precisión]]
- [[resumen/glosario/30-f-beta-score|Fβ Score]]
- [[resumen/glosario/25-falso-negativo|Falso negativo (FN)]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
