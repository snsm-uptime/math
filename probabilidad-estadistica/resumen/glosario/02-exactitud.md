---
aliases: ["Exactitud"]
categoria: "Calidad de datos"
---
# Exactitud

**Categoría:** Calidad de datos

## Definición

Grado en que los datos reflejan el fenómeno que se quiere medir. Se ve afectada por datos ruidosos, cobertura limitada del área del problema y modelos imperfectos.

## Cómo se lee

Se mejora con limpieza de datos, muestreo representativo y mejora de los modelos. Para un modelo de regresión, una métrica habitual es el coeficiente de determinación $R^2 = 1 - \frac{\sum (y_i - \hat y_i)^2}{\sum (y_i - \bar y)^2}$.

## Cuándo usar

Para hablar de la calidad y fiabilidad de los datos y de los análisis.

## Cuándo no usar

Para la métrica de clasificación [[resumen/glosario/23-verdadero-positivo|VP]] / ([[resumen/glosario/23-verdadero-positivo|VP]] + [[resumen/glosario/24-falso-positivo|FP]]): ésa es la [[resumen/glosario/16-precision|precisión]].

> **Nota.** El apunte usa la palabra "[[resumen/glosario/16-precision|precisión]]" con los dos sentidos. El resumen reserva Exactitud para la calidad de los datos.

## Ver también

- [[resumen/glosario/16-precision|Precisión]]
- [[resumen/glosario/17-tasa-de-aciertos|Tasa de aciertos]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
