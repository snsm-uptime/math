---
aliases: ["Impureza de Gini"]
categoria: "Modelos de machine learning"
---
# Impureza de Gini

**Categoría:** Modelos de machine learning

## Definición

Medida de la mezcla de clases en un nodo: G = 1 − Σ p_c². En problemas binarios, G = 2p(1 − p).

## Fórmula

$$
G = 1 - \sum_{c} p_c^2 \qquad \text{(binario: } G = 2\,p\,(1 - p)\text{)}
$$

Símbolos:

- $p_c$: proporción de la clase $c$ en el nodo.
- $p$: proporción de la clase 1 en un problema binario.

## Cómo se lee

Uno menos la suma de las proporciones al cuadrado. Es la probabilidad de equivocarse al etiquetar al azar una observación del nodo respetando sus proporciones: 0 en un nodo puro, 0.5 como máximo con dos clases.

## Ejemplo

Nodo con 6 "Sí" y 4 "No": $G = 1 - (0.6^2 + 0.4^2) = 0.48$.

## Cuándo usar

Para medir la calidad de los cortes de un árbol de clasificación. Es el criterio por defecto de `DecisionTreeClassifier`.

## Cuándo no usar

En árboles de regresión, que miden los cortes con el error cuadrático.

## Ver también

- [[resumen/glosario/02-ganancia-de-informacion|Ganancia de información]]
- [[resumen/glosario/03-arbol-de-decision|Árbol de decisión]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/04-arboles-de-decision/04-arboles-de-decision|04 Árboles de decisión]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
- [[resumen/09-discrepancias/09-discrepancias|09 Discrepancias del material]]
