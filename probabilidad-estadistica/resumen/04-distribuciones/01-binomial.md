## Binomial

**Definición.** Número de éxitos en un número fijo $n$ de ensayos independientes, cada uno con dos resultados y probabilidad de éxito $p$.

**Fórmula:**

$$
P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad k = 0, 1, \dots, n
$$

**Símbolos.**

- $n$: número de ensayos.
- $k$: número de éxitos que se pregunta.
- $p$: probabilidad de éxito en cada ensayo.
- $\binom{n}{k}$: número de formas de elegir $k$ éxitos entre $n$ ensayos.

**Lectura en palabras.** Cuenta las formas de tener $k$ éxitos, multiplica por la probabilidad de cada combinación de éxitos y fracasos.

**Ejemplo: 4 de 10 artículos defectuosos con $p = 0.1$.**

$$
P(X = 4) = \binom{10}{4} (0.1)^4 (0.9)^6 = 210 \cdot 0.0001 \cdot 0.531 \approx 0.011
$$

**Cuándo usar.** Un número fijo de intentos, independientes, con la misma probabilidad de éxito. Por ejemplo, lanzamientos de una moneda o tiros libres.

**Cuándo no usar.** Cuando no hay un número fijo de intentos, o cuando el número de intentos es muy grande y la probabilidad muy pequeña. En ese caso la [[resumen/glosario/33-distribucion-de-poisson|Poisson]] es más sencilla y casi equivalente.
