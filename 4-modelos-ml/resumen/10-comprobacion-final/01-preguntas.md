## Preguntas

**1. (Aplicar)** Con $x = (1, 2, 3, 4)$ e $y = (2, 4, 5.8, 7.9)$, la recta ajustada es $\hat y = 0.05 + 1.95x$. ¿Cuánto vale el RMSE?

<details>
<summary>Respuesta</summary>

Residuos $(0, 0.05, -0.1, 0.05)$; MSE $= 0.015/4 = 0.00375$; RMSE $= \sqrt{0.00375} \approx 0.061$, en las unidades de $y$.

</details>

**2. (Conocer)** ¿Qué diferencia a la regularización L1 de la L2?

<details>
<summary>Respuesta</summary>

L1 (Lasso) penaliza $\lambda \sum \lvert \beta_i \rvert$ y lleva coeficientes exactamente a cero: selecciona variables. L2 (Ridge) penaliza $\lambda \sum \beta_i^2$ y los encoge sin anularlos.

</details>

**3. (Elegir)** El $R^2$ de entrenamiento es 0.98 y el de validación cruzada 0.55. ¿Qué pasa y qué haces?

<details>
<summary>Respuesta</summary>

[[resumen/glosario/09-sobreajuste|Sobreajuste]]. Opciones: más datos, más regularización o un modelo más simple.

</details>

**4. (Aplicar)** Una regresión logística da $z = 0$ para una observación con $y = 1$. ¿Cuánto vale su log-loss?

<details>
<summary>Respuesta</summary>

$p = \sigma(0) = 0.5$ y la pérdida es $-\ln(0.5) = \ln 2 \approx 0.693$.

</details>

**5. (Conocer)** ¿Qué representa cada punto de la curva ROC?

<details>
<summary>Respuesta</summary>

Un umbral de decisión: su tasa de falsos positivos en el eje horizontal y su tasa de verdaderos positivos en el vertical.

</details>

**6. (Aplicar)** Un nodo tiene 3 observaciones de la clase A y 7 de la clase B. ¿Cuál es su impureza de Gini?

<details>
<summary>Respuesta</summary>

$G = 2 \cdot 0.3 \cdot 0.7 = 0.42$.

</details>

**7. (Elegir)** El árbol sin límite de profundidad acierta el 100 % del entrenamiento. ¿Lo entregas?

<details>
<summary>Respuesta</summary>

No sin validarlo: casi cualquier árbol sin límite memoriza el entrenamiento. Elige la profundidad con validación cruzada o poda con coste-complejidad.

</details>

**8. (Conocer)** ¿Qué es el OOB score de un Random Forest y por qué es útil?

<details>
<summary>Respuesta</summary>

La métrica calculada sobre las observaciones que cada árbol dejó fuera de su muestra bootstrap (≈ 36.8 %), evaluadas solo con los árboles que no las vieron. Estima el error de generalización sin reservar datos.

</details>

**9. (Elegir)** Una SVM con kernel RBF y $C = 100$ dibuja una frontera muy retorcida. ¿Qué cambias?

<details>
<summary>Respuesta</summary>

Bajas $C$ (margen más ancho, más tolerancia a errores) y revisas $\gamma$. Afina los dos juntos con `GridSearchCV`.

</details>

**10. (Elegir)** Datos tabulares complejos, sin necesidad de explicar cada decisión y con poco tiempo de ajuste. ¿Qué modelo pruebas?

<details>
<summary>Respuesta</summary>

Random Forest: buen rendimiento sin mucho ajuste manual. Gradient Boosting podría rendir algo más, pero pide más ajuste de hiperparámetros.

</details>
