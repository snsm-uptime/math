## Teorema de Bayes

**Definición.** Actualiza la probabilidad de una hipótesis cuando llega nueva evidencia.

**Fórmula:**

$$
P(A \mid B) = \frac{P(B \mid A) \, P(A)}{P(B)}
$$

**Lectura en palabras.** Empiezas con lo que creías antes de ver la evidencia, la multiplicas por lo compatible que es la evidencia con esa hipótesis y la divides por lo probable que es la evidencia en total.

**Símbolos y términos.**

- $P(A \mid B)$: **[[resumen/glosario/15-probabilidad-a-posteriori|probabilidad a posteriori]]** de A dado B. Es la creencia después de ver la evidencia.
- $P(B \mid A)$: **verosimilitud** de B suponiendo A.
- $P(A)$: **[[resumen/glosario/13-probabilidad-a-priori|probabilidad a priori]]** de A. Es la creencia antes de ver la evidencia.
- $P(B)$: **[[resumen/glosario/14-probabilidad-marginal|probabilidad marginal]]** de B. Se descompone así en problemas binarios:

$$
P(B) = P(B \mid A) \, P(A) + P(B \mid \bar A) \, P(\bar A)
$$

**Ejemplo construido (cáncer y tabaquismo).** Datos: $P(\text{Cáncer}) = 0.10$, $P(\text{Fumador}) = 0.30$ y $P(\text{Fumador} \mid \text{Cáncer}) = 0.50$.

$$
P(\text{Cáncer} \mid \text{Fumador}) = \frac{0.50 \cdot 0.10}{0.30} \approx 0.167
$$

Entre las personas fumadoras, la probabilidad de cáncer es de 16.7%.

**Ejemplo del apunte (prueba para la Enfermitis).** Una enfermedad afecta al 1% de la población. La prueba da positivo en el 98% de los enfermos y en el 2% de los sanos.

$$
P(\text{Pos}) = 0.98 \cdot 0.01 + 0.02 \cdot 0.99 = 0.0296
$$

$$
P(E \mid \text{Pos}) = \frac{0.98 \cdot 0.01}{0.0296} \approx 0.331
$$

Una prueba fiable al 98% deja la probabilidad real en 33.1%. La causa es la [[resumen/glosario/13-probabilidad-a-priori|probabilidad a priori]] tan baja: la enfermedad es rara.

**Cuándo usar.** Para invertir una probabilidad condicional, es decir, para pasar de $P(\text{evidencia} \mid \text{hipótesis})$ a $P(\text{hipótesis} \mid \text{evidencia})$.

**Cuándo no usar.** Cuando $P(B) = 0$. La fórmula no está definida, porque el [[resumen/glosario/09-evento|evento]] de evidencia no puede ocurrir. Antes de aplicar Bayes, verifica que la evidencia sea posible.
