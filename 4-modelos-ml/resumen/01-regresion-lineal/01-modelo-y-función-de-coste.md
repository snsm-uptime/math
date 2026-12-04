## Modelo y función de coste

**Definición.** La [[resumen/glosario/04-regresion-lineal|regresión lineal]] modela la relación entre una variable objetivo $y$ y una o más variables predictoras $x$ mediante una función lineal. Entrenarla es encontrar los coeficientes que minimizan la [[resumen/glosario/08-funcion-de-coste|función de coste]]: la suma de los cuadrados de los residuos.

**Fórmula** (una variable):

$$
y = \beta_0 + \beta_1 x
$$

$$
J(\beta) = \sum_{i=1}^{m} \bigl(y_i - (\beta_0 + \beta_1 x_i)\bigr)^2
$$

**Lectura en palabras.** La predicción es una recta: $\beta_0$ es el valor cuando $x = 0$ y $\beta_1$ lo que sube $y$ por cada unidad de $x$. El coste suma, para cada observación, la distancia al cuadrado entre el valor real y la recta.

**Símbolos.**

- $y$: variable objetivo (la que se predice).
- $x$: variable predictora.
- $\beta_0$: intercepto.
- $\beta_1$: pendiente.
- $m$: número de observaciones.
- $y_i - (\beta_0 + \beta_1 x_i)$: residuo de la observación $i$.

**Ejemplo del apunte.** Con $x = (1, 2, 3, 4)$ e $y = (2, 4, 5.8, 7.9)$, el ajuste da $\beta_0 = 0.05$ y $\beta_1 = 1.95$. Las predicciones son $(2, 3.95, 5.9, 7.85)$ y los residuos $(0, 0.05, -0.1, 0.05)$, así que $J(\beta) = 0.015$.

**Antes de aplicarla, comprueba** que la relación es lineal, que la varianza de los residuos es constante (sin heterocedasticidad) y que los residuos se distribuyen al azar alrededor de 0 y, en lo posible, de forma aproximadamente normal (Q-Q plot).

**Cuándo usar.** Para predecir un valor numérico continuo cuando la relación con las variables es aproximadamente lineal y se quiere entender el efecto de cada variable: ventas a partir del precio, precio de una vivienda a partir de su tamaño.

**Cuándo no usar.** Si los residuos muestran una curva o se ensanchan al crecer $x$: el modelo lineal no basta. Tampoco para clasificar; para eso está la [[resumen/glosario/05-regresion-logistica|regresión logística]].
