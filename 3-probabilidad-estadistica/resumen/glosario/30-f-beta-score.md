---
aliases: ["Fβ Score", "Fβ"]
categoria: "Clasificación"
---
# Fβ Score

**Categoría:** Clasificación · **Símbolo:** $F_\beta$

## Definición

Generalización del [[resumen/glosario/27-f1-score|F1 Score]] que permite dar más peso a la [[resumen/glosario/18-sensibilidad|sensibilidad]] ($\beta > 1$) o a la [[resumen/glosario/16-precision|precisión]] ($\beta < 1$).

## Fórmula

$$
F_\beta = (1 + \beta^2) \cdot \frac{\text{Precisión} \cdot \text{Sensibilidad}}{\beta^2 \cdot \text{Precisión} + \text{Sensibilidad}}
$$

Símbolos:

- $\beta$: peso relativo de la [[resumen/glosario/18-sensibilidad|sensibilidad]] frente a la [[resumen/glosario/16-precision|precisión]]. Con $\beta = 1$ equivale al [[resumen/glosario/27-f1-score|F1]].

## Cómo se lee

$\beta > 1$ pesa más la [[resumen/glosario/18-sensibilidad|sensibilidad]] (útil si los [[resumen/glosario/25-falso-negativo|falsos negativos]] son críticos). $\beta < 1$ pesa más la [[resumen/glosario/16-precision|precisión]] (útil si los [[resumen/glosario/24-falso-positivo|falsos positivos]] son costosos).

## Ejemplo

Con [[resumen/glosario/16-precision|precisión]] 0.80 y [[resumen/glosario/18-sensibilidad|sensibilidad]] 0.889, $F_2 \approx 0.870$, mayor que el [[resumen/glosario/27-f1-score|F1]] de 0.842 porque la [[resumen/glosario/18-sensibilidad|sensibilidad]] es la más alta de las dos.

## Cuándo usar

Detección de enfermedades (β > 1) o filtros de spam (β < 1).

## Cuándo no usar

Cuando ambos errores pesan igual: basta el [[resumen/glosario/27-f1-score|F1]].

## Ver también

- [[resumen/glosario/27-f1-score|F1 Score]]
- [[resumen/glosario/18-sensibilidad|Sensibilidad]]
- [[resumen/glosario/16-precision|Precisión]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
