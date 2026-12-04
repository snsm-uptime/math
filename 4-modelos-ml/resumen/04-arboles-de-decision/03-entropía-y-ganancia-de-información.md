## Entropía y ganancia de información

**Definición.** La **entropía** es otra medida de impureza, basada en la teoría de la información. La [[resumen/glosario/02-ganancia-de-informacion|ganancia de información]] de un corte es cuánto baja la impureza: la impureza del padre menos la media de las impurezas de los hijos, ponderada por su número de observaciones.

**Fórmula** (con entropía, como en el apunte):

$$
IG(S, A) = H(S) - \sum_{v \in \text{Valores}(A)} \frac{\lvert S_v \rvert}{\lvert S \rvert}\, H(S_v)
$$

**Lectura en palabras.** A la entropía del conjunto original se le resta la entropía de cada subconjunto que deja el atributo, pesada por su tamaño. El atributo con mayor ganancia es el elegido para dividir el nodo.

**Símbolos.**

- $S$: conjunto de observaciones del nodo.
- $A$: atributo con el que se divide.
- $\text{Valores}(A)$: valores posibles de $A$.
- $S_v$: subconjunto de $S$ en el que $A$ vale $v$.
- $H$: entropía.

**Ejemplo del notebook.** Comparando el criterio Gini y el criterio entropía con validación cruzada sobre varios datasets, las diferencias son marginales. La entropía tiende a dar divisiones algo más balanceadas.

**Cuándo usar.** `criterion="entropy"` en `DecisionTreeClassifier`, si hay un motivo teórico. En la práctica, Gini y entropía dan árboles muy parecidos.

**Cuándo no usar.** Con atributos de muchos valores distintos: la ganancia de información los favorece indebidamente. Por eso se usan a menudo la impureza de Gini o la razón de ganancia.
