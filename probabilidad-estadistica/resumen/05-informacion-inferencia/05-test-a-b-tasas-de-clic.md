## Test A/B: tasas de clic

**Caso del apunte.** La empresa TechAI prueba un nuevo diseño de landing page. Diseño A (actual) y Diseño B (nuevo).

1. **Hipótesis.**
   - [[resumen/glosario/40-hipotesis-nula|H₀]]: no hay diferencia entre A y B en tasa de clics.
   - [[resumen/glosario/41-hipotesis-alternativa|Hₐ]]: la tasa de B es significativamente distinta de la de A (mayor o menor).
2. **Datos.** 1000 visitantes ven A y 150 hacen clic. 1000 ven B y 180 hacen clic.
3. **Cálculo.** Con $p_A = 0.15$, $p_B = 0.18$ y la tasa global $p = \frac{150 + 180}{2000} = 0.165$:

$$
t = \frac{p_A - p_B}{\sqrt{p(1 - p)\left(\frac{1}{n_A} + \frac{1}{n_B}\right)}} = \frac{-0.03}{\sqrt{0.165 \cdot 0.835 \cdot 0.002}} \approx -1.81
$$

Con $df = \min(n_A, n_B) - 1 = 999$, el [[resumen/glosario/42-valor-p|valor P]] bilateral es $\approx 0.07$.

4. **Decisión.** Con umbral 0.05, $0.07 > 0.05$: **no se rechaza [[resumen/glosario/40-hipotesis-nula|H₀]]**. No se puede afirmar con seguridad que B sea mejor.

**Nota sobre el nombre.** El apunte llama "estadística t" a este estadístico, pero la fórmula es la de una comparación de proporciones con [[resumen/glosario/06-varianza|varianza]] agrupada. Se usa aquí tal como lo define el apunte, con $df = \min(n) - 1$ y [[resumen/glosario/42-valor-p|valor P]] bilateral.

**Cuándo usar.** Para comparar dos tasas de conversión con muestras independientes y grandes, con una regla de decisión fijada de antemano.

**Cuándo no usar.** Si miras los datos todos los días y te detienes al primer resultado significativo, la probabilidad de error se dispara. Tampoco cambies el umbral después de ver el resultado.

**Caso límite: [[resumen/glosario/42-valor-p|valor P]] igual al umbral.** La regla declarada antes del experimento decide. Reporta el [[resumen/glosario/42-valor-p|valor P]] y no cambies el umbral después de ver los datos.
