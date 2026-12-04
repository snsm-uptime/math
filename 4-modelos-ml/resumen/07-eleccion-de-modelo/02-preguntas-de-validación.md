## Preguntas de validación

**1. (Elegir)** Debes explicar a un comité por qué se rechaza cada solicitud de crédito. ¿Árbol de decisión o Random Forest?

<details>
<summary>Respuesta</summary>

Árbol de decisión: sus reglas se leen directamente. Random Forest suele rendir más, pero combina cientos de árboles y no da una regla única.

</details>

**2. (Elegir)** Quieres predecir el precio de una vivienda y la relación con el tamaño es aproximadamente lineal. ¿Qué modelo pruebas primero?

<details>
<summary>Respuesta</summary>

Regresión lineal. Es el modelo de referencia; solo si los residuos muestran una curva pasas a la polinomial.

</details>

**3. (Elegir)** Dos modelos dan el mismo $R^2$ en validación cruzada; uno es una regresión lineal y otro un polinomio de grado 2. ¿Cuál entregas?

<details>
<summary>Respuesta</summary>

La regresión lineal: el mismo rendimiento con menos complejidad, menos riesgo de [[resumen/glosario/09-sobreajuste|sobreajuste]] y una interpretación más sencilla.

</details>
