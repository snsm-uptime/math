Pregunta 1

¿Qué fórmula es la más útil para saber si las clases están balanceadas?

- A) $p_k = n_k / N$
- B) Coeficiente de correlación de Pearson $r$
- C) Los autovalores del PCA
- D) Z-score $z = (x - \mu) / \sigma$

Respuesta correcta: A

$p_k = n_k / N$ da la proporción de cada clase sobre el total. Es la misma idea que la Distribución de probabilidad de la variable target: te dice qué parte de las galaxias pertenece a cada clase.

Con los datos del ejercicio:

- $p_{\text{elliptical}} = 9404 / 11787 \approx 0{,}798$
- $p_{\text{spiral}} = 2383 / 11787 \approx 0{,}202$

Las otras opciones no sirven para esto. La correlación de Pearson mide la relación entre dos variables, el PCA reduce dimensiones y el Z-score compara un valor con la media de su variable.

---

1. Cuenta por clase: $n_k$ = número de filas con la clase $k$.

2. Proporción de cada clase: $p_k = \dfrac{n_k}{N}$, donde $N = 11{,}787$ es el total.
   - Qué hace: convierte los conteos en proporciones que se pueden comparar.
   - Ejemplo: $p_{\text{espiral}} = \dfrac{2383}{11787} \approx 0.2022$.

3. Índice de desbalance: $R = \dfrac{n_{\max}}{n_{\min}}$.
   - Qué hace: indica cuántos ejemplos de la clase mayoritaria hay por cada ejemplo de la clase minoritaria.
   - Ejemplo: $R = \dfrac{9404}{2383} \approx 3.95$, es decir, hay aproximadamente 4 elípticas por cada espiral.

4. Exactitud (_accuracy_): $\text{Acc} = \dfrac{TP + TN}{TP + TN + FP + FN}$.
   - Qué hace: es la proporción de predicciones correctas.
   - Por qué importa aquí: un modelo que siempre responde "elíptica" obtiene $\text{Acc} = p_{\text{elíptica}} \approx 0.7978$, aunque nunca encuentre una sola espiral.

5. Sensibilidad (_recall_) de la clase espiral: $\text{Recall} = \dfrac{TP}{TP + FN}$.
   - Qué hace: es la proporción de espirales reales que el modelo logra encontrar.
   - Por qué importa: para el modelo que "siempre responde elíptica", $TP = 0$, por lo que la sensibilidad es 0.
