## Log-loss

**Definición.** [[resumen/glosario/08-funcion-de-coste|Función de coste]] de la regresión logística: la **entropía cruzada** media entre las etiquetas y las probabilidades estimadas, también llamada pérdida logística o *log-loss*.

**Fórmula.**

$$
J(\beta) = -\frac{1}{m}\sum_{i=1}^{m}\Bigl[y_i \log p(x_i) + (1 - y_i)\log\bigl(1 - p(x_i)\bigr)\Bigr]
$$

**Lectura en palabras.** La etiqueta actúa como interruptor. Si $y_i = 1$ solo queda $-\log p$: se quiere $p$ alta. Si $y_i = 0$ solo queda $-\log(1 - p)$: se quiere $p$ baja.

**Símbolos.**

- $y_i \in \{0, 1\}$: etiqueta real.
- $p(x_i)$: probabilidad estimada de la clase 1.
- $\log$: logaritmo natural.

**Ejemplo del notebook.** Para un caso positivo, predecir 0.9 cuesta $0.105$, predecir 0.6 cuesta $0.511$ y predecir 0.01 cuesta $4.605$. Un modelo que responde 0.5 a todo tiene pérdida $\ln 2 \approx 0.693$: es la referencia a batir.

**Cuándo usar.** Para entrenar y comparar modelos que dan probabilidades. Perdona las dudas y castiga con dureza los errores cometidos con mucha confianza.

**Cuándo no usar.** Para comunicar el rendimiento a negocio: no se lee como un porcentaje de aciertos. Úsala junto a la matriz de confusión o la [[resumen/glosario/22-auc|AUC]].
