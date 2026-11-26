---
aliases: ["Eventos independientes"]
categoria: "Probabilidad"
---
# Eventos independientes

**Categoría:** Probabilidad · **Símbolo:** $P(A \cap B) = P(A)\,P(B)$

## Definición

[[resumen/glosario/09-evento|Eventos]] en los que la ocurrencia de uno no altera la probabilidad del otro.

## Fórmula

$$
P(A \cap B) = P(A) \cdot P(B)
$$

## Cómo se lee

La probabilidad de que ocurran los dos es el producto de sus probabilidades. Sin independencia, se usa $P(A \cap B) = P(A)\,P(B \mid A)$.

## Ejemplo

Dos lanzamientos de una moneda justa: $P(\text{cara}_1 \cap \text{cara}_2) = 0.5 \cdot 0.5 = 0.25$.

## Cuándo usar

Cuando el resultado de un ensayo no influye en el siguiente, como en una [[resumen/glosario/31-distribucion-binomial|binomial]].

## Cuándo no usar

Cuando un [[resumen/glosario/09-evento|evento]] cambia las probabilidades del otro, por ejemplo al extraer cartas sin reemplazo.

## Ver también

- [[resumen/glosario/10-eventos-mutuamente-excluyentes|Eventos mutuamente excluyentes]]
- [[resumen/glosario/09-evento|Evento]]
- [[resumen/glosario/15-probabilidad-a-posteriori|Probabilidad a posteriori]]
- [[resumen/glosario/31-distribucion-binomial|Distribución binomial]]

## Aparece en

- [[resumen/02-reglas-y-bayes/02-reglas-y-bayes|02 Reglas y Bayes]]
- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
