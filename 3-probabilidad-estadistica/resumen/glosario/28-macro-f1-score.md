---
aliases: ["Macro F1 Score"]
categoria: "Clasificación"
---
# Macro F1 Score

**Categoría:** Clasificación

## Definición

Promedio del [[resumen/glosario/27-f1-score|F1]] de cada clase, con el mismo peso para todas las clases sin importar su tamaño.

## Fórmula

$$
\text{Macro F1} = \frac{1}{k}\sum_{j=1}^{k} F_1^{(j)}
$$

Símbolos:

- $k$: número de clases.
- $F_1^{(j)}$: [[resumen/glosario/27-f1-score|F1]] de la clase $j$.

## Ejemplo

Caso 4×4 del resumen: [[resumen/glosario/27-f1-score|F1]] por clase 0.833, 0.714, 0.571 y 0.743, así que el Macro F1 $\approx 0.715$.

## Cuándo usar

Cuando todas las clases importan por igual, aunque alguna sea pequeña.

## Cuándo no usar

Cuando importa el rendimiento global sobre todos los casos: usa el [[resumen/glosario/29-micro-f1-score|Micro F1]].

## Ver también

- [[resumen/glosario/29-micro-f1-score|Micro F1 Score]]
- [[resumen/glosario/27-f1-score|F1 Score]]
- [[resumen/glosario/22-matriz-de-confusion|Matriz de confusión]]

## Aparece en

- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
