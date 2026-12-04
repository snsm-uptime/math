---
aliases: ["Ganancia de información"]
categoria: "Modelos de machine learning"
---
# Ganancia de información

**Categoría:** Modelos de machine learning

## Definición

Reducción de la impureza que produce un corte: G_padre − G_corte, donde G_corte es la media de las impurezas de los hijos ponderada por el número de observaciones de cada uno.

## Fórmula

$$
\text{ganancia} = G_{\text{padre}} - \Bigl(\frac{n_{\text{izq}}}{n} G_{\text{izq}} + \frac{n_{\text{der}}}{n} G_{\text{der}}\Bigr)
$$

Con entropía, como en el apunte: $IG(S, A) = H(S) - \sum_{v} \frac{\lvert S_v \rvert}{\lvert S \rvert} H(S_v)$.

## Cómo se lee

La impureza del nodo padre menos la media de la impureza de los hijos, ponderada por el número de observaciones de cada hijo.

## Ejemplo

Nodo raíz con $G = 0.5$ dividido en dos hijos de 100 observaciones con $G = 0.18$ cada uno: ganancia $= 0.5 - 0.18 = 0.32$.

## Cuándo usar

Para elegir, en cada nodo, el corte que más reduce la impureza.

## Cuándo no usar

Con atributos de muchos valores distintos: la ganancia con entropía los favorece indebidamente.

## Ver también

- [[resumen/glosario/01-impureza-de-gini|Impureza de Gini]]
- [[resumen/glosario/03-arbol-de-decision|Árbol de decisión]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/04-arboles-de-decision/04-arboles-de-decision|04 Árboles de decisión]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
