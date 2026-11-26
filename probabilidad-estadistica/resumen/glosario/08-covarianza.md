---
aliases: ["Covarianza"]
categoria: "Probabilidad"
---
# Covarianza

**Categoría:** Probabilidad · **Símbolo:** $\operatorname{Cov}(X, Y)$

## Definición

Medida de la relación lineal entre dos [[resumen/glosario/03-variable-aleatoria|variables aleatorias]]: positiva si tienden a crecer juntas, negativa si una crece cuando la otra decrece.

## Fórmula

$$
\operatorname{Cov}(X, Y) = \mathbb{E}\bigl[(X - \mathbb{E}[X])(Y - \mathbb{E}[Y])\bigr]
$$

Símbolos:

- $\operatorname{Cov}(X, Y)$: covarianza entre $X$ e $Y$.
- $\mathbb{E}[X]$, $\mathbb{E}[Y]$: [[resumen/glosario/05-esperanza|esperanzas]] de cada variable.

## Cómo se lee

Multiplica las desviaciones de $X$ e $Y$ respecto a sus [[resumen/glosario/05-esperanza|esperanzas]]. Si el producto suele ser positivo, la covarianza es positiva. Si los positivos y negativos se cancelan, queda cerca de cero.

## Ejemplo

Horas de estudio $h = (1, 2, 3)$ y nota $n = (50, 60, 70)$: los productos de desviaciones son 10, 0 y 10, así que $\operatorname{Cov}(h, n) = 20/3 \approx 6.67 > 0$.

## Cuándo usar

Para saber si dos variables se mueven juntas.

## Cuándo no usar

Para comparar relaciones entre pares con unidades distintas: depende de la escala, y para eso se usa la correlación (la covarianza normalizada al intervalo $[-1, 1]$). Sólo captura relaciones lineales.

## Ver también

- [[resumen/glosario/06-varianza|Varianza]]
- [[resumen/glosario/05-esperanza|Esperanza]]
- [[resumen/glosario/03-variable-aleatoria|Variable aleatoria]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/01-fundamentos/01-fundamentos|01 Fundamentos]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
