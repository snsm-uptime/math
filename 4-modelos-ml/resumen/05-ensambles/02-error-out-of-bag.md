## Error out-of-bag

**Definición.** Cada árbol de un Random Forest deja fuera de su muestra bootstrap cerca del 36.8 % de las observaciones. Esas observaciones *out-of-bag* (OOB) se evalúan solo con los árboles que no las vieron, y forman un conjunto de validación gratuito.

**Fórmula.**

$$
\left(1 - \frac{1}{N}\right)^{N} \xrightarrow[N \to \infty]{} e^{-1} \approx 0.368
$$

**Lectura en palabras.** La probabilidad de que una observación no salga en ninguna de las $N$ extracciones con reemplazo tiende a $e^{-1}$.

**Símbolos.**

- $N$: número de observaciones.
- OOB score: métrica calculada sobre las observaciones out-of-bag (`oob_score=True`).

**Ejemplo del notebook.** Al aumentar el número de árboles, el OOB score y la tasa de aciertos de test crecen rápido y se estabilizan hacia los 100 árboles. El OOB score sigue muy de cerca a la de test.

**Cuándo usar.** Para estimar el error de generalización de un Random Forest sin reservar datos, y para elegir cuántos árboles bastan.

**Cuándo no usar.** Con modelos que no usan bootstrap: un árbol solo o el boosting no tienen observaciones out-of-bag.
