## Hiperplano y margen

**Definición.** Una [[resumen/glosario/20-maquina-de-vectores-de-soporte|máquina de vectores de soporte (SVM)]] busca, entre todos los hiperplanos que separan dos clases, el que maximiza el margen: la distancia a los puntos más cercanos de cada clase. Esos puntos son los vectores de soporte.

**Fórmula.**

$$
f(\mathbf{x}) = \mathbf{w}^\top \mathbf{x} + b = 0
$$

$$
\min_{\mathbf{w},\, b} \; \frac{1}{2}\lVert \mathbf{w} \rVert^2 \quad \text{s.a.} \quad y_i\,(\mathbf{w}^\top \mathbf{x}_i + b) \ge 1 \;\; \forall i
$$

**Lectura en palabras.** El hiperplano es el conjunto de puntos donde $f$ vale 0. Exigir $y_i f(\mathbf{x}_i) \ge 1$ obliga a cada punto a quedar en su lado y fuera del margen. El margen mide $2/\lVert \mathbf{w} \rVert$, así que maximizarlo equivale a minimizar $\lVert \mathbf{w} \rVert$.

**Símbolos.**

- $\mathbf{w}$: vector normal al hiperplano; $b$: término independiente.
- $y_i \in \{-1, +1\}$: etiqueta de la observación $i$.
- $2/\lVert \mathbf{w} \rVert$: anchura del margen.

**Ejemplo del notebook.** Con las dos primeras clases de Iris y dos variables (largo y ancho del sépalo), la SVM lineal separa bien las clases, y el gráfico marca el hiperplano, los márgenes y los vectores de soporte. Otro ejemplo separa tumores malignos y benignos de *breast cancer* con el radio medio y la textura media.

**Cuándo usar.** Clases con separación aproximadamente lineal, datasets pequeños o medianos.

**Cuándo no usar.** Con datasets muy grandes: pierde eficiencia. Sin estandarizar: se basa en distancias.
