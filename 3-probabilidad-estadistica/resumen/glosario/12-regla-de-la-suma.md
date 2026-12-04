---
aliases: ["Regla de la suma"]
categoria: "Probabilidad"
---
# Regla de la suma

**Categoría:** Probabilidad · **Símbolo:** $P(A \cup B)$

## Definición

Para dos [[resumen/glosario/09-evento|eventos]] A y B, $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Si A y B son [[resumen/glosario/10-eventos-mutuamente-excluyentes|mutuamente excluyentes]], $P(A \cap B) = 0$ y la regla queda $P(A) + P(B)$.

## Fórmula

$$
P(A \cup B) = P(A) + P(B) - P(A \cap B)
$$

Símbolos:

- $P(A \cup B)$: probabilidad de que ocurra A, B o ambos.
- $P(A \cap B)$: probabilidad de que ocurran A y B a la vez.

## Cómo se lee

Suma las probabilidades de A y de B y resta la parte que tienen en común, para no contarla dos veces.

## Ejemplo

Dado justo: $A$ = par, $B$ = mayor que 4. $P(A \cup B) = 3/6 + 2/6 - 1/6 = 4/6$.

## Cuándo usar

Para la probabilidad de la unión de dos [[resumen/glosario/09-evento|eventos]] cualesquiera.

## Cuándo no usar

Omitiendo la intersección cuando los [[resumen/glosario/09-evento|eventos]] se solapan.

> **Nota.** La fórmula general es la canónica: es verdadera para cualquier par de [[resumen/glosario/09-evento|eventos]], y la versión de [[resumen/glosario/10-eventos-mutuamente-excluyentes|eventos excluyentes]] es un caso particular. El apunte la presenta al revés; ver la nota de discrepancias.

## Ver también

- [[resumen/glosario/10-eventos-mutuamente-excluyentes|Eventos mutuamente excluyentes]]
- [[resumen/glosario/09-evento|Evento]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/02-reglas-y-bayes/02-reglas-y-bayes|02 Reglas y Bayes]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
