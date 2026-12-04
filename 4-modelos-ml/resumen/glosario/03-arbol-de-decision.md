---
aliases: ["Árbol de decisión"]
categoria: "Modelos de machine learning"
---
# Árbol de decisión

**Categoría:** Modelos de machine learning

## Definición

Modelo que divide los datos con cortes sobre una variable y un umbral hasta llegar a las hojas.

## Fórmula

No tiene una fórmula cerrada. Cada nodo aplica un corte $x_j \le t$ elegido por la mayor [[resumen/glosario/02-ganancia-de-informacion|ganancia de información]].

## Cómo se lee

Una cadena de preguntas de sí o no sobre una variable cada vez, hasta llegar a una hoja con la predicción.

## Ejemplo

Con 200 observaciones, la primera pregunta es "¿es $x_1 \le 0.191$?" y baja la impureza de 0.5 a 0.18. Con profundidad 3, el árbol acierta el 94.5 % del entrenamiento.

## Cuándo usar

Datos tabulares cuando hay que explicar las decisiones con reglas.

## Cuándo no usar

Sin limitar su profundidad o sin poda: tiende al [[resumen/glosario/09-sobreajuste|sobreajuste]].

## Ver también

- [[resumen/glosario/01-impureza-de-gini|Impureza de Gini]]
- [[resumen/glosario/02-ganancia-de-informacion|Ganancia de información]]

## Aparece en

- [[resumen/04-arboles-de-decision/04-arboles-de-decision|04 Árboles de decisión]]
- [[resumen/05-ensambles/05-ensambles|05 Ensambles]]
