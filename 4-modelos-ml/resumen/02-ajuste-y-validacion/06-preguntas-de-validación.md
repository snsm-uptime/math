## Preguntas de validación

**1. (Elegir)** Un polinomio de grado 2 sube el $R^2$ de entrenamiento a 0.61 y baja el de test de 0.48 a 0.41. ¿Qué diagnóstico das y qué modelo entregas?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/09-sobreajuste|Sobreajuste]]: entrenamiento sube y test baja. Entregas el modelo lineal, que generaliza mejor con menos complejidad.

</details>

**2. (Conocer)** En una curva de aprendizaje, las dos curvas convergen pronto a un valor bajo. ¿Conseguir más datos ayudará?

<details>
<summary>Respuesta</summary>

No. Es sesgo alto ([[resumen/glosario/10-infraajuste|infraajuste]]): el modelo es demasiado simple. Hace falta un modelo más expresivo o menos regularización.

</details>

**3. (Elegir)** Tienes 200 variables y sospechas que solo 15 son útiles. ¿Lasso o Ridge?

<details>
<summary>Respuesta</summary>

Lasso. La penalización $\lambda \sum \lvert \beta_i \rvert$ lleva coeficientes exactamente a cero y actúa como selección automática de variables. Ridge los encoge pero los conserva todos.

</details>

**4. (Aplicar)** Validación cruzada con $k = 5$ da los $R^2$ $(0.42, 0.50, 0.47, 0.53, 0.48)$. ¿Cuál es $\text{CV}_5$?

<details>
<summary>Respuesta</summary>

$(0.42 + 0.50 + 0.47 + 0.53 + 0.48)/5 = 2.40/5 = 0.48$.

</details>

**5. (Conocer)** ¿Qué ventaja tiene la validación cruzada frente a un único reparto entre entrenamiento y test?

<details>
<summary>Respuesta</summary>

La estimación es más estable, porque no depende de una sola partición, y aprovecha todos los datos: cada observación se usa para entrenar y, exactamente una vez, para validar.

</details>
