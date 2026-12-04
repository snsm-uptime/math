---
aliases: ["F1 Score"]
categoria: "Clasificación"
---
# F1 Score

**Categoría:** Clasificación · **Símbolo:** $F_1$

## Definición

Media armónica de la [[resumen/glosario/16-precision|precisión]] y la [[resumen/glosario/18-sensibilidad|sensibilidad]].

## Fórmula

$$
F_1 = 2 \cdot \frac{\text{Precisión} \cdot \text{Sensibilidad}}{\text{Precisión} + \text{Sensibilidad}}
$$

## Cómo se lee

Combina [[resumen/glosario/16-precision|precisión]] y [[resumen/glosario/18-sensibilidad|sensibilidad]] en un solo número. Como es una media armónica, se acerca al valor más bajo: con [[resumen/glosario/16-precision|precisión]] 1.0 y [[resumen/glosario/18-sensibilidad|sensibilidad]] 0.0, el F1 es 0 aunque la media aritmética sería 0.5.

## Ejemplo

Con [[resumen/glosario/16-precision|precisión]] 0.80 y [[resumen/glosario/18-sensibilidad|sensibilidad]] 0.889: $F_1 \approx 0.842$.

## Cuándo usar

Cuando necesitas un solo número y ambos tipos de error pesan por igual.

## Cuándo no usar

Cuando un tipo de error pesa más que el otro: usa el [[resumen/glosario/30-f-beta-score|Fβ Score]].

## Ver también

- [[resumen/glosario/30-f-beta-score|Fβ Score]]
- [[resumen/glosario/16-precision|Precisión]]
- [[resumen/glosario/18-sensibilidad|Sensibilidad]]
- [[resumen/glosario/28-macro-f1-score|Macro F1 Score]]
- [[resumen/glosario/29-micro-f1-score|Micro F1 Score]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
