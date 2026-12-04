## Exponencial

**Definición.** Tiempo entre [[resumen/glosario/09-evento|eventos]] sucesivos de un proceso de [[resumen/glosario/33-distribucion-de-poisson|Poisson]] con tasa $\lambda$.

**Fórmula (densidad):**

$$
f(x) = \lambda e^{-\lambda x}, \qquad x \ge 0
$$

**Símbolos.**

- $\lambda$: tasa de [[resumen/glosario/09-evento|eventos]] por unidad de tiempo.
- $x$: tiempo transcurrido.

**[[resumen/glosario/05-esperanza|Esperanza]].** $\mathbb{E}[X] = 1/\lambda$.

**Ejemplo: $\lambda = 0.1$ por minuto.** El tiempo medio entre [[resumen/glosario/09-evento|eventos]] es $1/0.1 = 10$ minutos. No confundir con la [[resumen/glosario/33-distribucion-de-poisson|Poisson]]: la [[resumen/glosario/36-distribucion-exponencial|exponencial]] mide el tiempo de espera, y la [[resumen/glosario/33-distribucion-de-poisson|Poisson]] cuenta los [[resumen/glosario/09-evento|eventos]].

**Propiedad clave: falta de memoria.** $P(X > s + t \mid X > s) = P(X > t)$. Lo que ya esperaste no cambia lo que te queda por esperar.

**Cuándo usar.** Tiempos entre llegadas de clientes, duración de llamadas o tiempo de espera en una cola, cuando los [[resumen/glosario/09-evento|eventos]] son independientes y con tasa constante.

**Cuándo no usar.** Cuando el riesgo cambia con el tiempo transcurrido, por ejemplo el desgaste de una pieza.
