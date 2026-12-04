## Entropía cruzada

**Definición.** Mide qué tan bien una distribución predicha $Q$ se ajusta a la distribución real $P$.

**Fórmula:**

$$
H(P, Q) = -\sum_{i} P(c_i) \log_2 Q(c_i)
$$

**Símbolos.**

- $P(c_i)$: probabilidad real de la clase $c_i$.
- $Q(c_i)$: probabilidad predicha por el modelo para la clase $c_i$.

**Ejemplo construido.** Una clase real: $P = (1, 0)$.

- Si el modelo predice $Q = (0.9, 0.1)$: $H = -\log_2 0.9 \approx 0.152$ bits.
- Si predice $Q = (0.5, 0.5)$: $H = -\log_2 0.5 = 1$ bit.

La predicción más cercana a la realidad tiene menor [[resumen/glosario/38-entropia-cruzada|entropía cruzada]].

**Por qué importa en IA.** Minimizar la [[resumen/glosario/38-entropia-cruzada|entropía cruzada]] hace que las predicciones se acerquen a los datos reales. Es la función de pérdida habitual en clasificación.

**Cuándo usar.** Para evaluar o entrenar un modelo que predice probabilidades de clase.

**Cuándo no usar.** Para medir la [[resumen/glosario/01-incertidumbre|incertidumbre]] de una sola distribución. Para eso se usa la [[resumen/glosario/37-entropia|entropía]].
