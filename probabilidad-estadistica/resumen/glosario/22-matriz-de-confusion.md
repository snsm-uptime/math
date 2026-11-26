---
aliases: ["Matriz de confusión"]
categoria: "Clasificación"
---
# Matriz de confusión

**Categoría:** Clasificación

## Definición

Tabla que cruza las predicciones del modelo con la realidad y muestra [[resumen/glosario/23-verdadero-positivo|VP]], [[resumen/glosario/26-verdadero-negativo|VN]], [[resumen/glosario/24-falso-positivo|FP]] y [[resumen/glosario/25-falso-negativo|FN]].

## Ejemplo

Caso de referencia ([[resumen/glosario/23-verdadero-positivo|VP]] = 40, [[resumen/glosario/24-falso-positivo|FP]] = 10, [[resumen/glosario/25-falso-negativo|FN]] = 5, [[resumen/glosario/26-verdadero-negativo|VN]] = 45):

|                   | Predicho positivo | Predicho negativo |
|-------------------|-------------------|-------------------|
| **Real positivo** | 40                | 5                 |
| **Real negativo** | 10                | 45                |

Con más de dos clases la matriz crece a $k \times k$: la diagonal son los aciertos y fuera de ella están los errores.

## Cuándo usar

Como punto de partida para calcular cualquier métrica de clasificación.

## Cuándo no usar

Como único resumen cuando hay muchas clases: conviene agregarla con [[resumen/glosario/28-macro-f1-score|Macro F1]] o [[resumen/glosario/29-micro-f1-score|Micro F1]].

## Ver también

- [[resumen/glosario/23-verdadero-positivo|Verdadero positivo (VP)]]
- [[resumen/glosario/24-falso-positivo|Falso positivo (FP)]]
- [[resumen/glosario/25-falso-negativo|Falso negativo (FN)]]
- [[resumen/glosario/26-verdadero-negativo|Verdadero negativo (VN)]]
- [[resumen/glosario/28-macro-f1-score|Macro F1 Score]]
- [[resumen/glosario/29-micro-f1-score|Micro F1 Score]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
