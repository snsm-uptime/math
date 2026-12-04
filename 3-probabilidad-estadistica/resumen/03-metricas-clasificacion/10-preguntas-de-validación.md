## Preguntas de validación

**1. (Aplicar)** Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40, [[resumen/glosario/24-falso-positivo|FP]] = 10, [[resumen/glosario/25-falso-negativo|FN]] = 5 y [[resumen/glosario/26-verdadero-negativo|VN]] = 45, calcula la [[resumen/glosario/16-precision|precisión]] y la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]].

<details>
<summary>Respuesta</summary>

[[resumen/glosario/16-precision|Precisión]] = 40 / (40 + 10) = **0.80**. [[resumen/glosario/17-tasa-de-aciertos|Tasa de aciertos]] = (40 + 45) / 100 = **0.85**. La [[resumen/glosario/16-precision|precisión]] sólo mira las predicciones positivas; la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]] cuenta todos los casos.

</details>

**2. (Elegir)** Un test de detección de una enfermedad grave tiene que encontrar casi todos los enfermos, aunque dé algunas falsas alarmas. ¿Qué métrica priorizas y con qué β?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/18-sensibilidad|Sensibilidad]], o [[resumen/glosario/30-f-beta-score|Fβ]] con β > 1 (por ejemplo, β = 2). Un [[resumen/glosario/25-falso-negativo|falso negativo]] es grave, así que se penaliza más que un [[resumen/glosario/24-falso-positivo|falso positivo]].

</details>

**3. (Elegir)** Un modelo tiene 4 clases. ¿Cuál de las dos métricas trata una clase rara con el mismo peso que una clase grande?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/28-macro-f1-score|Macro F1]]. Promedia el [[resumen/glosario/27-f1-score|F1]] de cada clase sin importar su tamaño.

</details>
