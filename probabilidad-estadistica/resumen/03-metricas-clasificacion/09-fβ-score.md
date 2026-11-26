## Fβ Score

**Fórmula:**

$$
F_\beta = (1 + \beta^2) \cdot \frac{\text{Precisión} \cdot \text{Sensibilidad}}{\beta^2 \cdot \text{Precisión} + \text{Sensibilidad}}
$$

**Símbolos.**

- $\beta$: peso relativo de la [[resumen/glosario/18-sensibilidad|sensibilidad]] frente a la [[resumen/glosario/16-precision|precisión]].

**Interpretación.**

- $\beta = 1$: equivale al [[resumen/glosario/27-f1-score|F1]].
- $\beta > 1$: pesa más la [[resumen/glosario/18-sensibilidad|sensibilidad]]. Útil cuando los [[resumen/glosario/25-falso-negativo|falsos negativos]] son críticos, como en la detección de enfermedades.
- $\beta < 1$: pesa más la [[resumen/glosario/16-precision|precisión]]. Útil cuando los [[resumen/glosario/24-falso-positivo|falsos positivos]] son costosos, como en un filtro de spam.

**Ejemplo.** Con [[resumen/glosario/16-precision|precisión]] 0.80 y [[resumen/glosario/18-sensibilidad|sensibilidad]] 0.889, $F_2 \approx 0.870$. Es mayor que el [[resumen/glosario/27-f1-score|F1]] de 0.842 porque la [[resumen/glosario/18-sensibilidad|sensibilidad]] es la más alta de las dos y $\beta = 2$ le da más peso.
