## Covarianza Cov(X, Y)

**Definición.** Mide la relación lineal entre dos variables. Es positiva si tienden a crecer juntas, negativa si una crece cuando la otra decrece, y cercana a cero si no hay relación lineal.

**Fórmula:**

$$
\operatorname{Cov}(X, Y) = \mathbb{E}\bigl[(X - \mathbb{E}[X])(Y - \mathbb{E}[Y])\bigr]
$$

**Lectura en palabras.** Para cada observación, mira si $X$ está por encima o por debajo de su [[resumen/glosario/05-esperanza|esperanza]], haz lo mismo con $Y$ y multiplica las dos desviaciones. Si el producto suele ser positivo, la [[resumen/glosario/08-covarianza|covarianza]] es positiva.

**Símbolos.**

- $\operatorname{Cov}(X, Y)$: [[resumen/glosario/08-covarianza|covarianza]] entre $X$ e $Y$.
- $\mathbb{E}[X]$, $\mathbb{E}[Y]$: [[resumen/glosario/05-esperanza|esperanzas]] de cada variable.

**Ejemplo construido.** Tres estudiantes con horas de estudio $h = (1, 2, 3)$ y nota $n = (50, 60, 70)$. Las [[resumen/glosario/05-esperanza|esperanzas]] son $\mathbb{E}[h] = 2$ y $\mathbb{E}[n] = 60$. Los productos de desviaciones son $(-1)(-10) = 10$, $0 \cdot 0 = 0$ y $(1)(10) = 10$. Entonces:

$$
\operatorname{Cov}(h, n) = \frac{10 + 0 + 10}{3} \approx 6.67 > 0
$$

La [[resumen/glosario/08-covarianza|covarianza]] es positiva: más horas se asocian con más nota.

**Cuándo usar.** Para saber si dos variables se mueven juntas, por ejemplo horas de estudio y nota.

**Cuándo no usar.** Para comparar la fuerza de la relación entre pares de variables con unidades distintas. La [[resumen/glosario/08-covarianza|covarianza]] depende de la escala; para comparar se usa la correlación, que es la [[resumen/glosario/08-covarianza|covarianza]] normalizada al intervalo $[-1, 1]$. Además, la [[resumen/glosario/08-covarianza|covarianza]] sólo captura relaciones lineales: dos variables pueden depender una de otra en un patrón circular y tener [[resumen/glosario/08-covarianza|covarianza]] cero.
