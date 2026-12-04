---
aliases: ["Precisión"]
categoria: "Métricas de clasificación"
---
# Precisión

**Categoría:** Métricas de clasificación

## Definición

Proporción de predicciones positivas que son realmente positivas: [[resumen/glosario/23-verdadero-positivo|VP]] / ([[resumen/glosario/23-verdadero-positivo|VP]] + [[resumen/glosario/24-falso-positivo|FP]]). Es el mismo cálculo que el [[resumen/glosario/20-valor-predictivo-positivo|valor predictivo positivo]].

## Fórmula

$$
\text{Precisión} = \frac{VP}{VP + FP}
$$

## Cómo se lee

De todo lo que el modelo marcó como positivo, ¿qué fracción acertó?

## Ejemplo

Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40 y [[resumen/glosario/24-falso-positivo|FP]] = 10: $\frac{40}{50} = 0.80$. Con la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]] se obtiene 0.85, que es otra métrica.

## Cuándo usar

Cuando un [[resumen/glosario/24-falso-positivo|falso positivo]] es costoso, como un filtro de spam que manda correo legítimo a la carpeta de spam.

## Cuándo no usar

Cuando importa encontrar todos los positivos reales: la precisión no mira los [[resumen/glosario/25-falso-negativo|falsos negativos]].

## Ver también

- [[resumen/glosario/20-valor-predictivo-positivo|Valor predictivo positivo]]
- [[resumen/glosario/18-sensibilidad|Sensibilidad]]
- [[resumen/glosario/27-f1-score|F1 Score]]
- [[resumen/glosario/17-tasa-de-aciertos|Tasa de aciertos]]
- [[resumen/glosario/02-exactitud|Exactitud]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
