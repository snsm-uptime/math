## Interpretación de coeficientes

**Definición.** En un modelo lineal $\hat y = \beta_0 + \sum_j \beta_j x_j$, el coeficiente $\beta_j$ es el cambio esperado en $\hat y$ cuando $x_j$ aumenta una unidad y el resto de variables se mantienen constantes.

**Fórmula** (estandarización previa):

$$
z_j = \frac{x_j - \bar x_j}{s_j}
$$

**Lectura en palabras.** A cada variable se le resta su media y se divide por su **desviación estándar**. Todas quedan con media 0 y desviación 1, y sus coeficientes pasan a ser comparables.

**Símbolos.**

- $\beta_j$: coeficiente de la variable $j$.
- $\bar x_j$, $s_j$: media y desviación estándar de la variable $j$.
- $z_j$: variable estandarizada.

**Ejemplo del notebook.** En `insurance.csv`, la edad está en años, el IMC en $\text{kg}/\text{m}^2$ y `smoker` es 0 o 1. Sin estandarizar, sus coeficientes no se pueden comparar. Tras estandarizar con `StandardScaler`, domina con diferencia `smoker`; la edad y el IMC suman, pero con mucho menos peso.

**Cuándo usar.** Para saber qué variable influye más en la predicción: estandariza, vuelve a entrenar y compara los $\lvert \beta_j \rvert$.

**Cuándo no usar.** No compares coeficientes en bruto de variables con escalas distintas. Si dos variables están muy correlacionadas (multicolinealidad), sus coeficientes pueden salir grandes y de signo opuesto: la regularización los estabiliza.
