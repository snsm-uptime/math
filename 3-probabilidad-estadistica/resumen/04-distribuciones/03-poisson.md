## Poisson

**Definición.** Número de [[resumen/glosario/09-evento|eventos]] raros que ocurren en un intervalo fijo de tiempo o espacio, con tasa media $\lambda$.

**Fórmula:**

$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \dots
$$

**Símbolos.**

- $\lambda$: número medio de [[resumen/glosario/09-evento|eventos]] en el intervalo. Es también la [[resumen/glosario/06-varianza|varianza]]: $\mathbb{E}[X] = \operatorname{Var}[X] = \lambda$.
- $k!$: factorial de $k$.
- $e$: base del logaritmo natural.

**Ejemplo: $\lambda = 5$ llamadas por minuto.** Probabilidad de exactamente 3 llamadas en un minuto:

$$
P(X = 3) = \frac{5^3 e^{-5}}{3!} \approx 0.140
$$

**Cuándo usar.** Conteos de [[resumen/glosario/11-eventos-independientes|eventos independientes]], en un intervalo fijo, con una tasa conocida: llamadas, correos, errores de tipeo.

**Cuándo no usar.** Cuando conoces un número fijo de ensayos con probabilidad de éxito no minúscula. Para eso, usa la [[resumen/glosario/31-distribucion-binomial|binomial]]. Tampoco sirve para tiempos entre [[resumen/glosario/09-evento|eventos]]; eso es la [[resumen/glosario/36-distribucion-exponencial|exponencial]].
