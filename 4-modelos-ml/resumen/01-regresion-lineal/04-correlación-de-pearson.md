## Correlación de Pearson

**Definición.** El [[resumen/glosario/18-coeficiente-de-correlacion-de-pearson|coeficiente de correlación de Pearson]] $r$ resume en un número entre $-1$ y $1$ la fuerza y el sentido de la relación lineal entre dos variables. Es la **covarianza** normalizada por la **desviación estándar** de cada variable, así que no depende de la escala.

**Fórmula.**

$$
r = \frac{\sum_{i=1}^{n} (x_i - \bar x)(y_i - \bar y)}{\sqrt{\sum_{i=1}^{n} (x_i - \bar x)^2}\,\sqrt{\sum_{i=1}^{n} (y_i - \bar y)^2}}
$$

**Lectura en palabras.** El numerador mide si $x$ e $y$ se alejan de su media en el mismo sentido. El denominador lo divide por la dispersión de cada variable, para que el resultado no cambie al pasar de centímetros a metros.

**Símbolos.**

- $x_i$, $y_i$: valores de cada variable en la observación $i$.
- $\bar x$, $\bar y$: medias de cada variable.
- $r = 1$: relación lineal positiva perfecta. $r = -1$: negativa perfecta. $r = 0$: sin relación lineal.

**Ejemplo del apunte.** Con $x = (1, 2, 3, 4)$ e $y = (2, 4, 5.8, 7.9)$, $r \approx 0.9996$. En el dataset `insurance.csv`, la variable con mayor correlación con el coste del seguro (`charges`) es `smoker`, con $r \approx 0.79$, muy por encima de la edad o del IMC.

**Usos en machine learning.** Matriz de correlación (un $r$ por cada par de variables) para el análisis exploratorio, selección de variables (quitar una de dos muy correlacionadas) y detección de multicolinealidad.

**Cuándo usar.** Para medir una relación lineal entre dos variables continuas.

**Cuándo no usar.** Si la relación es curva: usa correlaciones de rangos (Spearman o Kendall). Si hay valores atípicos: un solo punto alejado puede mover $r$. Y nunca para concluir causalidad: dos variables pueden correlacionar porque ambas dependen de una tercera.
