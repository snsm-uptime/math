## Preguntas de validación

**1. (Elegir)** Se cuentan las llamadas que llegan a una centralita en un minuto. En promedio llegan 5 llamadas por minuto. ¿Qué distribución usas y cuál es $P(X = 3)$?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/33-distribucion-de-poisson|Poisson]] con $\lambda = 5$. $P(X = 3) = \frac{5^3 e^{-5}}{3!} \approx 0.140$. Es un conteo de [[resumen/glosario/09-evento|eventos]] raros en un intervalo fijo, no un número fijo de intentos.

</details>

**2. (Elegir)** Se revisan 10 artículos, cada uno defectuoso con probabilidad 0.1. ¿Por qué no usas [[resumen/glosario/33-distribucion-de-poisson|Poisson]] para calcular $P(X = 4)$?

<details>
<summary>Respuesta</summary>

Porque hay un número fijo de ensayos (10) con probabilidad de éxito no minúscula. La distribución correcta es la [[resumen/glosario/31-distribucion-binomial|binomial]]: $P(X = 4) \approx 0.011$. La [[resumen/glosario/33-distribucion-de-poisson|Poisson]] sólo aproxima a la [[resumen/glosario/31-distribucion-binomial|binomial]] cuando $n$ es grande y $p$ muy pequeño.

</details>

**3. (Aplicar)** Las llamadas llegan con tasa $\lambda = 0.1$ por minuto, con llegadas independientes. ¿Cuál es el tiempo esperado entre dos llamadas?

<details>
<summary>Respuesta</summary>

$1/\lambda = 10$ minutos. Es la [[resumen/glosario/05-esperanza|esperanza]] de la [[resumen/glosario/36-distribucion-exponencial|exponencial]], que mide el tiempo entre [[resumen/glosario/09-evento|eventos]], no el número de [[resumen/glosario/09-evento|eventos]].

</details>
