---
aliases: ["Eventos mutuamente excluyentes"]
categoria: "Probabilidad"
---
# Eventos mutuamente excluyentes

**Categoría:** Probabilidad · **Símbolo:** $A \cap B = \emptyset$

## Definición

[[resumen/glosario/09-evento|Eventos]] que no pueden ocurrir al mismo tiempo.

## Fórmula

$$
P(A \cup B) = P(A) + P(B)
$$

## Cómo se lee

Como no tienen resultados en común, $P(A \cap B) = 0$ y la [[resumen/glosario/12-regla-de-la-suma|regla de la suma]] pierde el término de intersección.

## Ejemplo

Con un dado justo, "sale 1" y "sale 6" son excluyentes: $P(1 \cup 6) = 1/6 + 1/6 = 1/3$. Con $P(A) = 0.2$ y $P(B) = 0.3$ excluyentes, $P(A \cup B) = 0.5$.

## Cuándo usar

Para simplificar la [[resumen/glosario/12-regla-de-la-suma|regla de la suma]] cuando los [[resumen/glosario/09-evento|eventos]] no se pueden solapar.

## Cuándo no usar

Si los [[resumen/glosario/09-evento|eventos]] se solapan: hay que usar la fórmula general con la intersección.

> **Nota.** Dos eventos excluyentes con probabilidad positiva no son independientes: si ocurre uno, el otro no puede ocurrir.

## Ver también

- [[resumen/glosario/12-regla-de-la-suma|Regla de la suma]]
- [[resumen/glosario/11-eventos-independientes|Eventos independientes]]
- [[resumen/glosario/09-evento|Evento]]

## Aparece en

- [[resumen/02-reglas-y-bayes/02-reglas-y-bayes|02 Reglas y Bayes]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
