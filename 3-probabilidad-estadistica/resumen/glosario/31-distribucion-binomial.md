---
aliases: ["Distribución binomial"]
categoria: "Distribuciones"
---
# Distribución binomial

**Categoría:** Distribuciones · **Símbolo:** $\operatorname{Bin}(n, p)$

## Definición

Distribución discreta que modela el número de éxitos en un número fijo $n$ de ensayos independientes idénticos, cada uno con dos resultados posibles y probabilidad de éxito $p$.

## Fórmula

$$
P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad k = 0, 1, \dots, n
$$

Símbolos:

- $n$: número de ensayos.
- $k$: número de éxitos por el que se pregunta.
- $p$: probabilidad de éxito en cada ensayo.
- $\binom{n}{k}$: formas de elegir $k$ éxitos entre $n$ ensayos.

## Cómo se lee

Cuenta las formas de obtener $k$ éxitos y multiplica por la probabilidad de cada combinación de éxitos y fracasos.

## Ejemplo

4 artículos defectuosos de 10, con $p = 0.1$: $P(X = 4) = 210 \cdot 0.1^4 \cdot 0.9^6 \approx 0.011$.

## Cuándo usar

Un número fijo de intentos independientes con la misma probabilidad de éxito: lanzamientos de moneda, tiros libres, pruebas de producción.

## Cuándo no usar

Cuando no hay un número fijo de intentos. Con $n$ grande y $p$ muy pequeño, la [[resumen/glosario/33-distribucion-de-poisson|distribución de Poisson]] es casi equivalente y más sencilla.

> **Nota.** Es una distribución puente: con $n$ grande y $p$ moderado se aproxima a una [[resumen/glosario/32-distribucion-normal|distribución normal]], y con $n$ grande y $p$ muy pequeño, a una de [[resumen/glosario/33-distribucion-de-poisson|Poisson]] con $\lambda = np$.

## Ver también

- [[resumen/glosario/33-distribucion-de-poisson|Distribución de Poisson]]
- [[resumen/glosario/32-distribucion-normal|Distribución normal]]
- [[resumen/glosario/11-eventos-independientes|Eventos independientes]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
