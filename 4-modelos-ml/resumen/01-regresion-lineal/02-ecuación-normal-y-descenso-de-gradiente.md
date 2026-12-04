## Ecuación normal y descenso de gradiente

**Definición.** Dos caminos para encontrar los $\beta$ que minimizan $J(\beta)$. La ecuación normal da la solución exacta de una vez. El [[resumen/glosario/06-descenso-de-gradiente|descenso de gradiente]] parte de unos $\beta$ cualesquiera y los mejora paso a paso.

**Fórmula.**

$$
\hat\beta = (X^\top X)^{-1} X^\top y
$$

$$
\beta \leftarrow \beta - \eta \, \nabla J(\beta)
$$

**Lectura en palabras.** La ecuación normal sale de derivar $J(\beta)$, igualar a cero y despejar. El descenso de gradiente mueve los coeficientes en el sentido contrario al gradiente, que es donde el coste más baja, con pasos de tamaño $\eta$.

**Símbolos.**

- $X$: matriz de variables, una fila por observación.
- $X^\top$: traspuesta de $X$.
- $\hat\beta$: coeficientes estimados.
- $\nabla J(\beta)$: gradiente del coste, el vector de sus derivadas respecto a cada $\beta$.
- $\eta$: [[resumen/glosario/07-tasa-de-aprendizaje|tasa de aprendizaje]].

**Ejemplo.** `LinearRegression` de `scikit-learn` usa la vía exacta (mínimos cuadrados). `SGDRegressor` usa el descenso de gradiente.

**Cuándo usar.** La ecuación normal, con pocas variables: es exacta y no necesita ajustes. El descenso de gradiente, con muchas variables, y como base de modelos más complejos como las redes neuronales.

**Cuándo no usar.** La ecuación normal, cuando hay muchas variables (invertir $X^\top X$ cuesta del orden de $O(n^3)$) o cuando $X^\top X$ no es invertible porque hay variables redundantes.
