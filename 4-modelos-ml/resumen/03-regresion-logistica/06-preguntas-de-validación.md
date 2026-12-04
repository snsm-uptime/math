## Preguntas de validación

**1. (Aplicar)** Una observación tiene $z = 0$. ¿Qué probabilidad le asigna la regresión logística y qué clase predice con $\tau = 0.5$?

<details>
<summary>Respuesta</summary>

$p = 1/(1 + e^{0}) = 0.5$. Como $0.5 \ge 0.5$, predice la clase positiva. El modelo no se decanta: está en la frontera de decisión.

</details>

**2. (Aplicar)** Para un caso positivo ($y = 1$), el modelo predice $p = 0.6$. ¿Cuánto vale su log-loss?

<details>
<summary>Respuesta</summary>

$-\ln(0.6) \approx 0.511$.

</details>

**3. (Elegir)** En un cribado de cáncer, ¿subes o bajas el umbral respecto a 0.5?

<details>
<summary>Respuesta</summary>

Lo bajas. Un falso negativo (no detectar la enfermedad) es mucho más grave que un falso positivo. Bajar el umbral sube la sensibilidad a costa de la precisión.

</details>

**4. (Conocer)** Un modelo tiene AUC $= 0.45$. ¿Qué indica?

<details>
<summary>Respuesta</summary>

Que es peor que el azar. Suele indicar que las clases están invertidas: invertir sus predicciones daría AUC $= 0.55$.

</details>

**5. (Aplicar)** `LogisticRegression` con `C = 1` se entrena sobre 200 observaciones. ¿A qué $\lambda$ de la regularización L2 media equivale?

<details>
<summary>Respuesta</summary>

$\lambda = 1/(C \cdot n) = 1/(1 \cdot 200) = 0.005$.

</details>
