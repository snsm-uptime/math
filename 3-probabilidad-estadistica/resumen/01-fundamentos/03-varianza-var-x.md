## Varianza Var(X)

**Definición.** Cuánto se dispersan los valores de una variable alrededor de su [[resumen/glosario/05-esperanza|esperanza]].

**Fórmula:**

$$
\operatorname{Var}(X) = \mathbb{E}\bigl[(X - \mathbb{E}[X])^2\bigr]
$$

**Lectura en palabras.** Resta a cada valor la [[resumen/glosario/05-esperanza|esperanza]], eleva la diferencia al cuadrado y promedia. Elevar al cuadrado elimina el signo de las desviaciones y penaliza más los valores alejados.

**Símbolos.**

- $\operatorname{Var}(X)$: [[resumen/glosario/06-varianza|varianza]] de $X$.
- $\mathbb{E}[X]$: [[resumen/glosario/05-esperanza|esperanza]] de $X$.
- $(X - \mathbb{E}[X])^2$: desviación al cuadrado de cada valor.

**Ejemplo: dado justo.** Con $\mathbb{E}[X] = 3.5$:

$$
\operatorname{Var}(X) = \frac{1}{6}\sum_{x=1}^{6}(x - 3.5)^2 = \frac{35}{12} \approx 2.917
$$

**Cuándo usar.** Para comparar la dispersión de dos variables con la misma [[resumen/glosario/05-esperanza|esperanza]], o para cuantificar el riesgo de una magnitud aleatoria.

**Cuándo no usar.** Cuando necesitas interpretar la dispersión en las mismas unidades que los datos. La [[resumen/glosario/06-varianza|varianza]] está en unidades al cuadrado; para eso se usa la [[resumen/glosario/07-desviacion-estandar|desviación estándar]].
