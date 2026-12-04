## Entrenamiento paso a paso

**Definición.** La regresión logística no tiene solución cerrada: se entrena con [[resumen/glosario/06-descenso-de-gradiente|descenso de gradiente]], repitiendo cuatro pasos: predicción, pérdida, gradiente y actualización.

**Fórmula.**

$$
\nabla_w L = \frac{X^\top (p - y)}{n} \qquad \frac{\partial L}{\partial b} = \frac{1}{n}\sum_{i=1}^{n} (p_i - y_i)
$$

$$
w \leftarrow w - \alpha \, \nabla_w L \qquad b \leftarrow b - \alpha \, \frac{\partial L}{\partial b}
$$

**Lectura en palabras.** El error de cada observación es $p - y$. El gradiente de cada coeficiente es la media del error multiplicado por su variable; el del término independiente, la media del error. Cada parámetro se mueve un paso $\alpha$ en sentido contrario a su gradiente.

**Símbolos.**

- $w$: coeficientes; $b$: término independiente.
- $n$: número de observaciones.
- $\alpha$: [[resumen/glosario/07-tasa-de-aprendizaje|tasa de aprendizaje]].

**Ejemplo del notebook.** Con $w = 0$ y $b = 0$, la pérdida es $0.693$. Una sola actualización con $\alpha = 0.1$ la baja a $0.670$, y 500 iteraciones a $0.212$. Con 300 iteraciones: $\alpha = 0.01$ deja la pérdida en $0.379$, $\alpha = 0.1$ en $0.220$ y $\alpha = 1$ se estabiliza en $\approx 0.208$ en menos de 100 iteraciones.

**Regularización L2 en el bucle.** Basta con sumar $\lambda w$ al gradiente de $w$; $b$ no se penaliza. `LogisticRegression` aplica L2 por defecto con `C = 1`, que equivale a $\lambda = 1/(C \cdot n)$: con $n = 200$, $\lambda = 0.005$.

**Cuándo usar.** Para entender qué hace `fit` y para comprobar un gradiente con diferencias finitas antes de fiarse de él.

**Cuándo no usar.** No juzgues la convergencia solo por la pérdida: entre 500 y 2000 iteraciones la pérdida apenas cambia y los coeficientes sí. Con clases perfectamente separables y sin regularización, los coeficientes crecen sin límite.
