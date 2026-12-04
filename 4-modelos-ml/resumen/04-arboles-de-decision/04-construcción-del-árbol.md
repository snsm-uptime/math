## Construcción del árbol

**Definición.** Construir un árbol es repetir cuatro pasos en cada nodo hasta que todos sean hojas: medir la impureza, evaluar una pregunta, buscar la mejor pregunta y dividir.

**Fórmula.**

$$
G_{\text{corte}} = \frac{n_{\text{izq}}}{n}\,G_{\text{izq}} + \frac{n_{\text{der}}}{n}\,G_{\text{der}} \qquad \text{ganancia} = G_{\text{padre}} - G_{\text{corte}}
$$

**Lectura en palabras.** La impureza de un corte es la media de la impureza de sus dos hijos, ponderada por cuántas observaciones recibe cada uno. Un hijo muy puro con 3 observaciones no compensa otro muy mezclado con 197.

**Símbolos.**

- $n$: observaciones del nodo; $n_{\text{izq}}$, $n_{\text{der}}$: las que van a cada hijo.
- $G_{\text{izq}}$, $G_{\text{der}}$: impureza de Gini de cada hijo.

**Ejemplo del notebook (200 observaciones, dos clases a partes iguales).**

1. **Impureza.** El nodo raíz tiene $G = 0.5$.
2. **Evaluar una pregunta.** El corte inventado $x_1 \le 0$ deja 84 frente a 10 a la izquierda y 16 frente a 90 a la derecha: $G_{\text{corte}} = 0.225$.
3. **Mejor pregunta.** Se prueban todos los puntos medios entre valores consecutivos: 199 por variable, 398 en total. El mejor es $x_1 \le 0.191$, con $G_{\text{corte}} = 0.180$ y ganancia $0.5 - 0.18 = 0.32$.
4. **Dividir.** Quedan dos hijos de 100 observaciones, con 90 de una clase y 10 de la otra: $G = 2 \cdot 0.9 \cdot 0.1 = 0.18$ cada uno. Cada hijo repite el proceso.

**Propiedades.** El algoritmo es voraz: elige el mejor corte en cada nodo sin mirar más adelante. Es determinista, así que dos implementaciones correctas dan el mismo árbol salvo empates; `scikit-learn` resuelve los empates con `random_state`, que conviene fijar. Un nodo se convierte en hoja cuando es puro o cuando alcanza un límite, como `max_depth`.

**Cuándo usar.** Para entender qué hace `fit` de `DecisionTreeClassifier`.

**Cuándo no usar.** No busques un gradiente: la impureza en función del umbral tiene forma de dientes de sierra y no hay pendiente suave que seguir.
