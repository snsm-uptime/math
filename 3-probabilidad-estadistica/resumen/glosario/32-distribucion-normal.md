---
aliases: ["Distribución normal"]
categoria: "Distribuciones"
---
# Distribución normal

**Categoría:** Distribuciones · **Símbolo:** $N(\mu, \sigma^2)$

## Definición

Distribución continua en forma de campana, simétrica alrededor de su media $\mu$, con [[resumen/glosario/07-desviacion-estandar|desviación estándar]] $\sigma$.

## Fórmula

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2\right)
$$

Símbolos:

- $\mu$: centro de la campana.
- $\sigma$: [[resumen/glosario/07-desviacion-estandar|desviación estándar]], que fija su anchura.

## Cómo se lee

La densidad es máxima en $\mu$ y decrece simétricamente. Regla 68–95–99.7: aproximadamente el 68%, 95% y 99.7% de los valores cae a menos de $1\sigma$, $2\sigma$ y $3\sigma$ de $\mu$.

## Ejemplo

Alturas con $\mu = 170$ cm y $\sigma = 10$ cm: aproximadamente el 68% de las personas mide entre 160 y 180 cm.

## Cuándo usar

Para magnitudes que resultan de sumar muchos efectos pequeños e independientes (Teorema Central del Límite): alturas, puntajes de examen, errores de medición.

## Cuándo no usar

Con datos asimétricos o de colas pesadas. Antes de asumir normalidad, compruébala con un Q-Q plot o un test de bondad de ajuste.

## Ver también

- [[resumen/glosario/39-z-score|Z-score]]
- [[resumen/glosario/07-desviacion-estandar|Desviación estándar]]
- [[resumen/glosario/31-distribucion-binomial|Distribución binomial]]

## Aparece en

- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
- [[resumen/05b-ajuste-a-distribucion/05b-ajuste-a-distribucion|05b Ajuste a una distribución]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
