---
aliases: ["Estadístico t"]
categoria: "Inferencia"
---
# Estadístico t

**Categoría:** Inferencia · **Símbolo:** $t$

## Definición

Medida que compara dos tasas de conversión en términos de su error estándar, para decidir si la diferencia observada es significativa.

## Fórmula

$$
t = \frac{p_A - p_B}{\sqrt{p(1 - p)\left(\frac{1}{n_A} + \frac{1}{n_B}\right)}}
$$

Símbolos:

- $p_A$, $p_B$: tasas de conversión de cada diseño.
- $p$: tasa de conversión global.
- $n_A$, $n_B$: visitantes de cada grupo.

## Cómo se lee

Es la diferencia de tasas medida en errores estándar. Se compara con la distribución t con $df = \min(n_A, n_B) - 1$ grados de libertad.

## Ejemplo

1000 visitantes por diseño, 150 clics en A y 180 en B: $p = 0.165$ y $t \approx -1.81$. El [[resumen/glosario/42-valor-p|valor P]] bilateral es $\approx 0.07$.

## Cuándo usar

Para comparar dos tasas de conversión con muestras independientes y grandes.

## Cuándo no usar

Con muestras pequeñas o sin una regla de decisión fijada de antemano.

> **Nota.** El apunte llama "estadística t" a este estadístico, pero la fórmula es la de una comparación de proporciones con tasa agrupada. El resumen la usa tal como la define el apunte.

## Ver también

- [[resumen/glosario/42-valor-p|Valor P]]
- [[resumen/glosario/40-hipotesis-nula|Hipótesis nula (H₀)]]
- [[resumen/glosario/39-z-score|Z-score]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]

## Aparece en

- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
