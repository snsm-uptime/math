## Impureza de Gini

**Definición.** La [[resumen/glosario/01-impureza-de-gini|impureza de Gini]] mide lo mezcladas que están las clases en un nodo. Vale 0 si todas las observaciones son de la misma clase y es máxima cuando las clases están a partes iguales.

**Fórmula.**

$$
G = 1 - \sum_{c} p_c^2
$$

En un problema binario, con $p$ la proporción de la clase 1:

$$
G = 1 - \bigl[p^2 + (1 - p)^2\bigr] = 2\,p\,(1 - p)
$$

**Lectura en palabras.** Uno menos la suma de las proporciones de cada clase al cuadrado. Es la probabilidad de equivocarse si se etiqueta al azar una observación del nodo respetando sus proporciones.

**Símbolos.**

- $p_c$: proporción de la clase $c$ en el nodo.
- $p$: proporción de la clase 1 (problema binario).

**Ejemplo del notebook.** En el nodo raíz hay 6 "Sí" y 4 "No": $G = 1 - (0.6^2 + 0.4^2) = 1 - 0.52 = 0.48$. Un nodo con el 50 % de cada clase tiene $G = 0.5$, el máximo en un problema binario. La curva es simétrica: un 10 % de la clase 1 está igual de mezclado que un 90 %.

**Cuándo usar.** Es el criterio por defecto de `DecisionTreeClassifier`. Es algo más rápido que la entropía porque no usa logaritmos.

**Cuándo no usar.** Para regresión: los árboles de regresión miden la calidad de un corte con el error cuadrático, no con la impureza de clases.
