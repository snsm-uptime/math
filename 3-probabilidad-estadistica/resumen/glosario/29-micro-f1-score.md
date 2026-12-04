---
aliases: ["Micro F1 Score"]
categoria: "Clasificación"
---
# Micro F1 Score

**Categoría:** Clasificación

## Definición

[[resumen/glosario/27-f1-score|F1]] calculado sumando [[resumen/glosario/23-verdadero-positivo|VP]], [[resumen/glosario/24-falso-positivo|FP]] y [[resumen/glosario/25-falso-negativo|FN]] de todas las clases antes de dividir. En clasificación multiclase de una sola etiqueta coincide con la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]].

## Fórmula

$$
\text{Micro F1} = \frac{2\sum_j VP_j}{2\sum_j VP_j + \sum_j FP_j + \sum_j FN_j}
$$

## Ejemplo

Caso 4×4 del resumen: $\frac{2 \cdot 58}{116 + 22 + 22} = 0.725$, igual que la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]] $58/80$.

## Cuándo usar

Cuando importa el rendimiento global sobre todos los casos.

## Cuándo no usar

Cuando las clases pequeñas importan: las grandes dominan el resultado. Usa el [[resumen/glosario/28-macro-f1-score|Macro F1]].

## Ver también

- [[resumen/glosario/28-macro-f1-score|Macro F1 Score]]
- [[resumen/glosario/17-tasa-de-aciertos|Tasa de aciertos]]
- [[resumen/glosario/27-f1-score|F1 Score]]
- [[resumen/glosario/22-matriz-de-confusion|Matriz de confusión]]

## Aparece en

- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
