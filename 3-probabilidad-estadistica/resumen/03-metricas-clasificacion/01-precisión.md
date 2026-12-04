## Precisión

**Definición.** Proporción de las predicciones positivas que son realmente positivas. Es también el [[resumen/glosario/20-valor-predictivo-positivo|valor predictivo positivo]].

**Fórmula:**

$$
\text{Precisión} = \frac{VP}{VP + FP}
$$

**Lectura en palabras.** De todo lo que el modelo marcó como positivo, ¿qué fracción acertó?

**Ejemplo.** $\frac{40}{40 + 10} = 0.80$.

**Cuándo usar.** Cuando un [[resumen/glosario/24-falso-positivo|falso positivo]] es costoso. Por ejemplo, un filtro de spam que manda correo legítimo a la carpeta de spam.

**Cuándo no usar.** Cuando lo importante es encontrar todos los positivos reales. La [[resumen/glosario/16-precision|precisión]] no mira los [[resumen/glosario/25-falso-negativo|FN]].
