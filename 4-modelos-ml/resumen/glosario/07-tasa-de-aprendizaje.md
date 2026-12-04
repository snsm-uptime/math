---
aliases: ["Tasa de aprendizaje"]
categoria: "Modelos de machine learning"
---
# Tasa de aprendizaje

**Categoría:** Modelos de machine learning

## Definición

Tamaño η del paso que da el descenso de gradiente en cada iteración.

## Fórmula

$\eta$ (o $\alpha$) en $\beta \leftarrow \beta - \eta\, \nabla J(\beta)$.

## Cómo se lee

El tamaño de cada paso del descenso de gradiente.

## Ejemplo

Tras 300 iteraciones: $\eta = 0.01$ deja la pérdida en 0.379, $\eta = 0.1$ en 0.220 y $\eta = 1$ la estabiliza en ≈ 0.208.

## Cuándo usar

Ajústala viendo la pérdida por iteración: debe bajar de forma estable.

## Cuándo no usar

Valores demasiado grandes: la pérdida oscila o sube.

## Ver también

- [[resumen/glosario/06-descenso-de-gradiente|Descenso de gradiente]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/03-regresion-logistica/03-regresion-logistica|03 Regresión logística]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
