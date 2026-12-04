## Entropía

**Definición.** Medida de la [[resumen/glosario/01-incertidumbre|incertidumbre]] promedio de una distribución. Es alta cuando los resultados son igualmente probables y baja cuando casi siempre ocurre lo mismo.

**Fórmula (Shannon):**

$$
H(X) = -\sum_{i=1}^{n} p_i \log_2 p_i
$$

**Símbolos.**

- $H(X)$: [[resumen/glosario/37-entropia|entropía]] de la variable $X$.
- $p_i = P(X = x_i)$: probabilidad de cada resultado.
- $\log_2$: logaritmo en base 2. El resultado se expresa en **bits**. Por convenio, $0 \log 0 = 0$.

**Lectura en palabras.** Para cada resultado, mide su "sorpresa" $-\log_2 p_i$ (los [[resumen/glosario/09-evento|eventos]] improbables sorprenden más) y pondera por su probabilidad. La [[resumen/glosario/37-entropia|entropía]] es la sorpresa media.

**Propiedades.**

- $H(X) \ge 0$. Vale cero sólo si un resultado tiene probabilidad 1.
- $H(X) \le \log_2 n$. La igualdad se da sólo con una distribución uniforme.

**Ejemplo: uniforme sobre cuatro resultados.** $p_i = 1/4$ para cada uno.

$$
H(X) = -4 \cdot \frac{1}{4} \log_2 \frac{1}{4} = 2 \text{ bits}
$$

Es el máximo posible para cuatro resultados. Ningún resultado es preferible a otro.

**Caso sin [[resumen/glosario/01-incertidumbre|incertidumbre]].** Si sólo hay una opción con $p = 1$, la [[resumen/glosario/37-entropia|entropía]] es $0$ bits: no hay nada que no se sepa.

**Cuándo usar.** Para medir qué tan impredecible es una distribución, por ejemplo para comparar la diversidad de las predicciones de un modelo.

**Cuándo no usar.** Para comparar dos distribuciones entre sí. Para eso se usa la [[resumen/glosario/38-entropia-cruzada|entropía cruzada]].
