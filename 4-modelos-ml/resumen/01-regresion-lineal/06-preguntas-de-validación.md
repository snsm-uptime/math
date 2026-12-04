## Preguntas de validación

**1. (Aplicar)** Con $x = (1, 2, 3, 4)$, la recta ajustada es $\hat y = 0.05 + 1.95x$ y los valores reales son $y = (2, 4, 5.8, 7.9)$. ¿Cuánto valen el MAE y el MSE?

<details>
<summary>Respuesta</summary>

Las predicciones son $(2, 3.95, 5.9, 7.85)$ y los residuos $(0, 0.05, -0.1, 0.05)$. MAE $= (0 + 0.05 + 0.1 + 0.05)/4 = 0.05$. MSE $= (0 + 0.0025 + 0.01 + 0.0025)/4 = 0.00375$.

</details>

**2. (Conocer)** ¿Por qué el RMSE es más fácil de interpretar que el MSE?

<details>
<summary>Respuesta</summary>

Porque está en las mismas unidades que $y$. El MSE está en unidades al cuadrado: si $y$ son euros, el MSE son euros², y el RMSE vuelve a euros.

</details>

**3. (Elegir)** Tus datos tienen algunos valores atípicos que no quieres que dominen la evaluación. ¿Usas MAE o RMSE?

<details>
<summary>Respuesta</summary>

MAE. Penaliza los errores linealmente, mientras que el RMSE los eleva al cuadrado y un solo error grande pesa mucho más.

</details>

**4. (Elegir)** Tienes 50 000 variables. ¿Ecuación normal o descenso de gradiente?

<details>
<summary>Respuesta</summary>

Descenso de gradiente. La ecuación normal invierte $X^\top X$, que cuesta del orden de $O(n^3)$ con $n$ el número de variables, y se vuelve lenta con muchas variables.

</details>

**5. (Conocer)** Dos variables tienen $r = 0$. ¿Significa que no tienen ninguna relación?

<details>
<summary>Respuesta</summary>

No. Significa que no tienen relación **lineal**. Puede haber una relación curva, por ejemplo cuadrática, que Pearson no detecta.

</details>
