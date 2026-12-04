---
aliases: ["Descenso de gradiente"]
categoria: "Modelos de machine learning"
---
# Descenso de gradiente

**Categoría:** Modelos de machine learning

## Definición

Método iterativo que mueve los parámetros en sentido contrario al gradiente del coste: β ← β − η∇J(β).

## Fórmula

$$
\beta \leftarrow \beta - \eta\, \nabla J(\beta)
$$

## Cómo se lee

Mueve los parámetros un paso de tamaño $\eta$ en el sentido contrario al gradiente, que es donde el coste baja más.

## Ejemplo

En la regresión logística del notebook, una actualización con $\eta = 0.1$ baja la pérdida de 0.693 a 0.670.

## Cuándo usar

Cuando no hay solución cerrada (regresión logística) o hay demasiadas variables para la ecuación normal.

## Cuándo no usar

Con pocas variables en una regresión lineal: la ecuación normal da la solución exacta sin elegir $\eta$.

## Ver también

- [[resumen/glosario/07-tasa-de-aprendizaje|Tasa de aprendizaje]]
- [[resumen/glosario/08-funcion-de-coste|Función de coste]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/03-regresion-logistica/03-regresion-logistica|03 Regresión logística]]
