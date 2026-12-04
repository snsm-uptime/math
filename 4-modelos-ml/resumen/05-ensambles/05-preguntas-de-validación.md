## Preguntas de validación

**1. (Conocer)** ¿Qué dos fuentes de azar usa un Random Forest al entrenar cada árbol?

<details>
<summary>Respuesta</summary>

Una muestra bootstrap de las observaciones (con reemplazo) y un subconjunto aleatorio de variables en cada nodo.

</details>

**2. (Aplicar)** ¿Qué fracción de las observaciones queda fuera de una muestra bootstrap cuando $N$ es grande?

<details>
<summary>Respuesta</summary>

$(1 - 1/N)^N \to e^{-1} \approx 0.368$, es decir, cerca del 36.8 %. Con $N = 200$ ya da $0.367$.

</details>

**3. (Elegir)** Quieres la mayor precisión posible en datos tabulares y tienes tiempo para ajustar hiperparámetros. ¿Random Forest o Gradient Boosting?

<details>
<summary>Respuesta</summary>

Gradient Boosting. Corrige en serie los errores de los árboles anteriores y suele ser más potente, a cambio de ser más sensible a los hiperparámetros.

</details>

**4. (Elegir)** Una variable de ingresos tiene valores atípicos y un 8 % de `NaN` que parecen MCAR. ¿Media o mediana?

<details>
<summary>Respuesta</summary>

Mediana: es robusta a los valores atípicos, que desplazarían la media.

</details>

**5. (Conocer)** ¿Por qué no basta la tasa de aciertos para evaluar un modelo de churn?

<details>
<summary>Respuesta</summary>

Porque no dice qué errores comete. Un **falso negativo** (no detectar a un cliente que se va) no cuesta lo mismo que un **falso positivo**. La matriz de confusión separa los dos.

</details>
