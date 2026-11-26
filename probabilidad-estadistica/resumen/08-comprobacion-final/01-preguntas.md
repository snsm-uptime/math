## Preguntas

**1. (Conocer)** ¿Qué mide la [[resumen/glosario/07-desviacion-estandar|desviación estándar]] y en qué unidades se expresa, si la variable son euros?

<details>
<summary>Respuesta</summary>

Mide la dispersión típica de los valores alrededor de la [[resumen/glosario/05-esperanza|esperanza]]. Se expresa en euros (€), la misma unidad de la variable. La [[resumen/glosario/06-varianza|varianza]] se expresa en €².

</details>

**2. (Aplicar)** Un dado justo de seis caras. ¿Cuál es la [[resumen/glosario/05-esperanza|esperanza]]?

<details>
<summary>Respuesta</summary>

3.5. Es el promedio ponderado a largo plazo, no un resultado posible del dado.

</details>

**3. (Aplicar)** Con $P(\text{Cáncer}) = 0.10$, $P(\text{Fumador}) = 0.30$ y $P(\text{Fumador} \mid \text{Cáncer}) = 0.50$, ¿cuánto vale $P(\text{Cáncer} \mid \text{Fumador})$?

<details>
<summary>Respuesta</summary>

≈ 0.167, es decir, 16.7%. Es $\frac{0.50 \cdot 0.10}{0.30}$.

</details>

**4. (Aplicar)** Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40, [[resumen/glosario/24-falso-positivo|FP]] = 10, [[resumen/glosario/25-falso-negativo|FN]] = 5 y [[resumen/glosario/26-verdadero-negativo|VN]] = 45, ¿cuánto valen la [[resumen/glosario/16-precision|precisión]] y la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]]?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/16-precision|Precisión]] = 40 / 50 = **0.80**. [[resumen/glosario/17-tasa-de-aciertos|Tasa de aciertos]] = 85 / 100 = **0.85**.

</details>

**5. (Elegir)** Un modelo de detección de una enfermedad grave tiene que encontrar casi todos los enfermos. ¿Qué métrica eliges y por qué no [[resumen/glosario/27-f1-score|F1]]?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/18-sensibilidad|Sensibilidad]], o [[resumen/glosario/30-f-beta-score|Fβ]] con β > 1. Un [[resumen/glosario/25-falso-negativo|falso negativo]] es grave, y [[resumen/glosario/27-f1-score|F1]] pesa [[resumen/glosario/16-precision|precisión]] y [[resumen/glosario/18-sensibilidad|sensibilidad]] por igual.

</details>

**6. (Elegir)** En un conteo de llamadas por minuto con tasa media 5, ¿qué distribución usas? ¿Y para el tiempo entre llamadas?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/33-distribucion-de-poisson|Poisson]] para el conteo (λ = 5). [[resumen/glosario/36-distribucion-exponencial|Exponencial]] para el tiempo entre llamadas, con media 1/λ.

</details>

**7. (Aplicar)** Una distribución uniforme sobre cuatro resultados. ¿Cuánto vale su [[resumen/glosario/37-entropia|entropía]]?

<details>
<summary>Respuesta</summary>

2 bits. Es el máximo posible para cuatro resultados.

</details>

**8. (Aplicar)** Un valor es $x = 85$, con $\mu = 75$ y $\sigma = 5$. ¿Cuál es su [[resumen/glosario/39-z-score|Z-Score]]?

<details>
<summary>Respuesta</summary>

$z = 2$: dos [[resumen/glosario/07-desviacion-estandar|desviaciones estándar]] por encima de la media.

</details>

**9. (Aplicar)** Test A/B con 150 y 180 clics sobre 1000 visitantes cada uno, umbral 0.05. ¿Qué decides?

<details>
<summary>Respuesta</summary>

$t \approx -1.81$, [[resumen/glosario/42-valor-p|valor P]] bilateral $\approx 0.07$. No se rechaza [[resumen/glosario/40-hipotesis-nula|H₀]]: $0.07 > 0.05$.

</details>

**10. (Elegir)** Quieres comprobar si una muestra de alturas sigue la [[resumen/glosario/32-distribucion-normal|normal]] y te importa dónde falla el ajuste. ¿Qué herramienta usas?

<details>
<summary>Respuesta</summary>

Un Q-Q plot frente a la [[resumen/glosario/32-distribucion-normal|normal]], que diagnostica dónde se aleja la muestra. Si además necesitas un número, añade un test numérico. Para normalidad, Shapiro-Wilk; si te preocupan las colas, Anderson-Darling.

</details>

**11. (Conocer)** ¿Por qué la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]] puede engañar con clases desbalanceadas?

<details>
<summary>Respuesta</summary>

Porque un modelo que predice siempre la clase mayoritaria puede tener una [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]] alta sin detectar ninguna instancia de la clase minoritaria. Hay que mirar [[resumen/glosario/18-sensibilidad|sensibilidad]], [[resumen/glosario/19-especificidad|especificidad]] o [[resumen/glosario/27-f1-score|F1]]/[[resumen/glosario/30-f-beta-score|Fβ]].

</details>

**12. (Elegir)** En un problema de 4 clases, ¿qué promedio de [[resumen/glosario/27-f1-score|F1]] trata cada clase con el mismo peso sin importar su tamaño?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/28-macro-f1-score|Macro F1 Score]].

</details>

**13. (Conocer)** ¿Qué términos de Bayes son la [[resumen/glosario/13-probabilidad-a-priori|probabilidad a priori]] y la [[resumen/glosario/15-probabilidad-a-posteriori|probabilidad a posteriori]]?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/13-probabilidad-a-priori|A priori]]: $P(A)$, la creencia antes de ver la evidencia. [[resumen/glosario/15-probabilidad-a-posteriori|A posteriori]]: $P(A \mid B)$, la creencia después.

</details>

**14. (Aplicar)** Dos [[resumen/glosario/10-eventos-mutuamente-excluyentes|eventos mutuamente excluyentes]] tienen $P(A) = 0.2$ y $P(B) = 0.3$. ¿Cuánto vale $P(A \cup B)$?

<details>
<summary>Respuesta</summary>

0.5. Con $A \cap B = \emptyset$, la [[resumen/glosario/12-regla-de-la-suma|regla de la suma]] se reduce a $P(A) + P(B)$.

</details>

**15. (Conocer)** El apunte calcula la [[resumen/glosario/06-varianza|varianza]] de la aseguradora como 98 019 900 €². ¿Cuál es el valor correcto?

<details>
<summary>Respuesta</summary>

99 000 000 €². El error está en el cálculo del apunte. Ver [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]].

</details>
