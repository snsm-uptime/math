## Esperanza E[X]

**Definición.** Valor promedio que se espera de una [[resumen/glosario/03-variable-aleatoria|variable aleatoria]], ponderado por las probabilidades de cada resultado.

**Fórmula** (variable discreta):

$$
\mathbb{E}[X] = \sum_x x \cdot P(X = x)
$$

**Lectura en palabras.** Multiplica cada valor posible por la probabilidad de que ocurra y suma los resultados. Es una media ponderada: los valores probables pesan más.

**Símbolos.**

- $\mathbb{E}[X]$: [[resumen/glosario/05-esperanza|esperanza]] de la variable $X$.
- $x$: cada valor que puede tomar $X$.
- $P(X = x)$: probabilidad de que $X$ tome el valor $x$.

**Ejemplo: dado justo.** Cada cara tiene probabilidad $1/6$.

$$
\mathbb{E}[X] = \frac{1}{6}(1 + 2 + 3 + 4 + 5 + 6) = \frac{21}{6} = 3.5
$$

El resultado 3.5 no es una cara del dado. Es un promedio a largo plazo: si tiras el dado muchas veces, la media de los resultados tiende a 3.5.

**Cuándo usar.** Para predecir el promedio a largo plazo de una magnitud aleatoria, por ejemplo el pago medio de una aseguradora.

**Cuándo no usar.** Para predecir un resultado concreto. La [[resumen/glosario/05-esperanza|esperanza]] puede no ser un valor que la variable tome nunca.
