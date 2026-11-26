## Normal

**Definición.** Distribución continua y simétrica con forma de campana, caracterizada por su [[resumen/glosario/05-esperanza|esperanza]] $\mu$ y su [[resumen/glosario/07-desviacion-estandar|desviación estándar]] $\sigma$.

**Fórmula (densidad):**

$$
f(x) = \frac{1}{\sigma \sqrt{2\pi}} \exp\left(-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2\right)
$$

**Símbolos.**

- $\mu$: [[resumen/glosario/05-esperanza|esperanza]]. Indica dónde está el centro de la campana.
- $\sigma$: [[resumen/glosario/07-desviacion-estandar|desviación estándar]]. Indica qué tan ancha es.
- $\exp$: función exponencial.

**Lectura en palabras.** La densidad es mayor cerca de $\mu$ y decrece simétricamente. Cuanto más lejos de $\mu$, menos probable.

**Regla 68–95–99.7.** Aproximadamente el 68% de los valores cae a menos de $1\sigma$ de $\mu$, el 95% a menos de $2\sigma$ y el 99.7% a menos de $3\sigma$.

**Ejemplo: alturas con $\mu = 170$ cm y $\sigma = 10$ cm.** El intervalo $[160, 180]$ es $\mu \pm 1\sigma$. Por la regla 68–95–99.7, aproximadamente el 68% de las personas mide entre 160 y 180 cm.

**¿Por qué es tan común?** El Teorema Central del Límite dice que la suma de muchos efectos pequeños e independientes tiende a una [[resumen/glosario/32-distribucion-normal|normal]], sin importar la forma de cada efecto. La altura o el error de medición son sumas de muchas causas pequeñas.

**Cuándo usar.** Para magnitudes que resultan de muchos efectos pequeños: alturas, puntajes de examen, errores de medición.

**Cuándo no usar.** Cuando la variable tiene colas pesadas o es asimétrica, por ejemplo tiempos de espera o ingresos. Antes de asumir normalidad, verifícalo con [[resumen/05b-ajuste-a-distribucion/05b-ajuste-a-distribucion|05b Ajuste a una distribución]].
