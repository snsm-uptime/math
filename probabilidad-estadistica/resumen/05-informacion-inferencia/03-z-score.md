## Z-Score

**Definición.** Número de [[resumen/glosario/07-desviacion-estandar|desviaciones estándar]] que un valor se aleja de la media.

**Fórmula:**

$$
z = \frac{x - \mu}{\sigma}
$$

**Símbolos.**

- $x$: valor que se evalúa.
- $\mu$: [[resumen/glosario/05-esperanza|esperanza]] de la distribución.
- $\sigma$: [[resumen/glosario/07-desviacion-estandar|desviación estándar]].

**Ejemplo.** Con $x = 85$, $\mu = 75$ y $\sigma = 5$:

$$
z = \frac{85 - 75}{5} = 2
$$

El valor está dos [[resumen/glosario/07-desviacion-estandar|desviaciones estándar]] por encima de la media. Un $z$ negativo indicaría que está por debajo.

**Cuándo usar.** Para comparar magnitudes con escalas distintas, detectar valores atípicos o preprocesar variables antes de entrenar modelos sensibles a la escala.

**Cuándo no usar.** Cuando la distribución es muy asimétrica. El [[resumen/glosario/39-z-score|Z-Score]] no la corrige; sólo centra y escala.
