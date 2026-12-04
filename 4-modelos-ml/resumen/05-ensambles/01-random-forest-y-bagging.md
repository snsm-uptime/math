## Random Forest y bagging

**Definición.** Random Forest es un ensamble de [[resumen/glosario/03-arbol-de-decision|árboles de decisión]]. Cada árbol se entrena sobre una muestra bootstrap de las observaciones y, en cada nodo, considera solo un subconjunto aleatorio de las variables. La predicción final agrega la de todos los árboles: voto mayoritario en clasificación, media en regresión.

**Fórmula** (agregación en regresión):

$$
\hat y = \frac{1}{B}\sum_{b=1}^{B} \hat y_b
$$

**Lectura en palabras.** *Bagging* (*Bootstrap Aggregating*) tiene dos pasos. Bootstrap: de un conjunto $D$ con $N$ puntos se toman $N$ muestras con reemplazo, así que $D'$ puede repetir puntos y omitir otros. Agregación: se promedian (o se votan) las predicciones de los $B$ árboles.

**Símbolos.**

- $B$: número de árboles (`n_estimators`).
- $\hat y_b$: predicción del árbol $b$.
- $D'$: muestra bootstrap de $D$.

**Ejemplo del notebook.** En un dataset simple (Iris), el bosque apenas mejora al árbol. En uno complejo (Wine), con más variables y clases que se solapan, la ventaja se nota. La importancia de variables del bosque es más estable que la de un árbol, porque promedia la de 200 árboles.

**Cuándo usar.** Problemas tabulares complejos donde se busca buen rendimiento sin mucho ajuste manual.

**Cuándo no usar.** Cuando hay que explicar cada decisión: el bosque es menos interpretable que un solo árbol. En problemas simples, un árbol basta.
