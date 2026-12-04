---
aliases: ["Probabilidad a posteriori"]
categoria: "Probabilidad"
---
# Probabilidad a posteriori

**Categoría:** Probabilidad · **Símbolo:** $P(A \mid B)$

## Definición

Probabilidad de un [[resumen/glosario/09-evento|evento]] después de observar evidencia. En el Teorema de Bayes, $P(A \mid B)$.

## Fórmula

$$
P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}
$$

Símbolos:

- $P(B \mid A)$: verosimilitud de la evidencia $B$ suponiendo $A$.
- $P(A)$: [[resumen/glosario/13-probabilidad-a-priori|probabilidad a priori]].
- $P(B)$: [[resumen/glosario/14-probabilidad-marginal|probabilidad marginal]].

## Cómo se lee

Combina la creencia inicial con lo compatible que es la evidencia con la hipótesis. La probabilidad a posteriori de hoy puede ser la [[resumen/glosario/13-probabilidad-a-priori|a priori]] de mañana.

## Ejemplo

- Cáncer y tabaquismo: $\frac{0.50 \cdot 0.10}{0.30} \approx 0.167$.
- Enfermitis: $\frac{0.98 \cdot 0.01}{0.0296} \approx 0.331$.

## Cuándo usar

Para saber qué tan creíble es una hipótesis tras ver la evidencia.

## Cuándo no usar

Cuando $P(B) = 0$: la fórmula no está definida, porque la evidencia no puede ocurrir.

## Ver también

- [[resumen/glosario/13-probabilidad-a-priori|Probabilidad a priori]]
- [[resumen/glosario/14-probabilidad-marginal|Probabilidad marginal]]

## Aparece en

- [[resumen/02-reglas-y-bayes/02-reglas-y-bayes|02 Reglas y Bayes]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
