## F1 Score

**Definición.** Media armónica de la [[resumen/glosario/16-precision|precisión]] y la [[resumen/glosario/18-sensibilidad|sensibilidad]].

**Fórmula:**

$$
F_1 = 2 \cdot \frac{\text{Precisión} \cdot \text{Sensibilidad}}{\text{Precisión} + \text{Sensibilidad}}
$$

**Lectura en palabras.** Combina [[resumen/glosario/16-precision|precisión]] y [[resumen/glosario/18-sensibilidad|sensibilidad]] en un solo número. Como es una media armónica, se acerca al valor más bajo de las dos: si cualquiera es baja, el [[resumen/glosario/27-f1-score|F1]] también.

**Ejemplo.** Con [[resumen/glosario/16-precision|precisión]] 0.80 y [[resumen/glosario/18-sensibilidad|sensibilidad]] 0.889: $F_1 \approx 0.842$.

**Cuándo usar.** Cuando necesitas un solo número y ambos tipos de error importan por igual.

**Cuándo no usar.** Cuando un tipo de error pesa más que el otro. Usa [[resumen/glosario/30-f-beta-score|Fβ]].
