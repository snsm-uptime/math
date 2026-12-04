---
aliases: ["Probabilidad marginal"]
categoria: "Probabilidad"
---
# Probabilidad marginal

**Categoría:** Probabilidad · **Símbolo:** $P(B)$

## Definición

Probabilidad de un [[resumen/glosario/09-evento|evento]] sin condicionar a otro. En el Teorema de Bayes, $P(B)$.

## Fórmula

$$
P(B) = P(B \mid A)\,P(A) + P(B \mid \bar A)\,P(\bar A)
$$

Símbolos:

- $\bar A$: complemento de $A$, es decir, que no ocurra $A$.

## Cómo se lee

En problemas binarios, se obtiene sumando la probabilidad de la evidencia en cada una de las dos hipótesis.

## Ejemplo

- Cáncer y tabaquismo: $P(\text{Fumador}) = 0.30$.
- Enfermitis: $P(\text{Pos}) = 0.98 \cdot 0.01 + 0.02 \cdot 0.99 = 0.0296$.

## Cuándo usar

Como denominador del Teorema de Bayes.

## Cuándo no usar

Para multiplicar probabilidades de [[resumen/glosario/09-evento|eventos]] dependientes: en ese caso hay que usar la probabilidad condicional.

## Ver también

- [[resumen/glosario/13-probabilidad-a-priori|Probabilidad a priori]]
- [[resumen/glosario/15-probabilidad-a-posteriori|Probabilidad a posteriori]]

## Aparece en

- [[resumen/02-reglas-y-bayes/02-reglas-y-bayes|02 Reglas y Bayes]]
