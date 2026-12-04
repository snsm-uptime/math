## Sigmoide y probabilidad

**Definición.** La [[resumen/glosario/05-regresion-logistica|regresión logística]] estima la probabilidad $p(x)$ de que una observación pertenezca a la clase positiva. Calcula una puntuación lineal $z$ y la convierte en probabilidad con la función sigmoide.

**Fórmula.**

$$
z = \beta_0 + \beta_1 x \qquad p(x) = \sigma(z) = \frac{1}{1 + e^{-z}}
$$

**Lectura en palabras.** Cada variable suma o resta puntos a favor de la clase 1 según su coeficiente. La sigmoide aplasta esa puntuación, que puede valer $-7$ o $+12$, al intervalo $(0, 1)$ sin alterar el orden.

**Símbolos.**

- $z$: puntuación lineal. En el notebook de ejemplo, $z = Xw + b$.
- $\sigma$: función sigmoide (logística).
- $p(x)$: probabilidad estimada de la clase positiva.

**Ejemplo del notebook.** Con coeficientes inventados $w = (1, 0.5)$ y $b = 0$, la primera observación da $z = -0.592$ y $p = 0.356$. Propiedades: $z = 0$ da $p = 0.5$; pasar de $z = 0$ a $z = 1$ sube la probabilidad $\approx 0.231$; a partir de $z \approx 4$ la curva se satura.

**Cuándo usar.** Clasificación binaria donde interesa la probabilidad además de la clase: riesgo de crédito, probabilidad de enfermedad, clic o compra, fraude.

**Cuándo no usar.** Cuando la frontera entre clases es claramente curva: la frontera de la regresión logística es lineal, salvo que se añadan variables transformadas.
