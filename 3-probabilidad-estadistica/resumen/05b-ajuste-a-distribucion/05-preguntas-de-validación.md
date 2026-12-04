## Preguntas de validación

**1. (Conocer)** Para una muestra de alturas, escribe [[resumen/glosario/40-hipotesis-nula|H₀]] y [[resumen/glosario/41-hipotesis-alternativa|Hₐ]] para comprobar si sigue una [[resumen/glosario/32-distribucion-normal|distribución normal]]. Si el [[resumen/glosario/42-valor-p|valor P]] es 0.001, ¿qué concluyes?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/40-hipotesis-nula|H₀]]: $X \sim N(\mu, \sigma^2)$ frente a [[resumen/glosario/41-hipotesis-alternativa|Hₐ]]: $X \not\sim N(\mu, \sigma^2)$. Con [[resumen/glosario/42-valor-p|valor P]] = 0.001, se rechaza [[resumen/glosario/40-hipotesis-nula|H₀]]: los datos son muy poco compatibles con la [[resumen/glosario/32-distribucion-normal|normal]].

</details>

**2. (Elegir)** Tienes una muestra con colas pesadas y quieres comprobar si sigue una distribución concreta. ¿Qué test numérico eliges y por qué?

<details>
<summary>Respuesta</summary>

Anderson-Darling. Es una versión de Kolmogorov-Smirnov ponderada hacia las colas, así que detecta mejor el desajuste en los extremos. Shapiro-Wilk sólo sirve para normalidad, y Kolmogorov-Smirnov es menos sensible en las colas.

</details>

**3. (Elegir)** Quieres saber *dónde* falla el ajuste de una muestra a la [[resumen/glosario/32-distribucion-normal|normal]], no sólo si falla. ¿Qué herramienta usas?

<details>
<summary>Respuesta</summary>

Un Q-Q plot. Muestra qué parte de la distribución se aleja de la teórica: el centro, una cola o un valor atípico.

</details>
