---
aliases: ["Valor predictivo positivo"]
categoria: "Clasificación"
---
# Valor predictivo positivo

**Categoría:** Clasificación

## Definición

Proporción de [[resumen/glosario/23-verdadero-positivo|verdaderos positivos]] entre todas las predicciones positivas: [[resumen/glosario/23-verdadero-positivo|VP]] / ([[resumen/glosario/23-verdadero-positivo|VP]] + [[resumen/glosario/24-falso-positivo|FP]]). Es la misma fórmula que la [[resumen/glosario/16-precision|precisión]].

## Fórmula

$$
\text{VPP} = \frac{VP}{VP + FP}
$$

## Cómo se lee

Si el modelo dice "positivo", ¿cuánto me creo ese resultado?

## Ejemplo

Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40 y [[resumen/glosario/24-falso-positivo|FP]] = 10: $0.80$.

## Cuándo usar

Para saber qué tan fiable es una predicción positiva concreta.

## Ver también

- [[resumen/glosario/16-precision|Precisión]]
- [[resumen/glosario/21-valor-predictivo-negativo|Valor predictivo negativo]]

## Aparece en

- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
