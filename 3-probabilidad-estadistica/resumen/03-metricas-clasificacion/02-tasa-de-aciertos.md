## Tasa de aciertos

**Definición.** Proporción de predicciones correctas sobre el total.

**Fórmula:**

$$
\text{Tasa de aciertos} = \frac{VP + VN}{VP + FP + VN + FN}
$$

**Ejemplo.** $\frac{40 + 45}{100} = 0.85$.

**Cuándo usar.** Como resumen rápido cuando las clases tienen tamaños parecidos.

**Cuándo no usar.** Con clases desbalanceadas. Si el 99% de los casos son negativos, un modelo que siempre predice negativo tiene una [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]] del 99% y no detecta ningún positivo. En ese caso usa [[resumen/glosario/18-sensibilidad|sensibilidad]], [[resumen/glosario/19-especificidad|especificidad]] o [[resumen/glosario/27-f1-score|F1]]/[[resumen/glosario/30-f-beta-score|Fβ]].
