## Preguntas de validación

**1. (Aplicar)** Un nodo tiene 6 observaciones de la clase "Sí" y 4 de la clase "No". ¿Cuál es su impureza de Gini?

<details>
<summary>Respuesta</summary>

$G = 1 - (0.6^2 + 0.4^2) = 1 - 0.52 = 0.48$. Con la forma binaria: $2 \cdot 0.6 \cdot 0.4 = 0.48$.

</details>

**2. (Aplicar)** Un nodo de 200 observaciones ($G = 0.5$) se divide en dos hijos de 100, cada uno con 90 de una clase y 10 de la otra. ¿Cuánto vale la ganancia del corte?

<details>
<summary>Respuesta</summary>

Cada hijo: $G = 2 \cdot 0.9 \cdot 0.1 = 0.18$. Corte: $\frac{100}{200} \cdot 0.18 + \frac{100}{200} \cdot 0.18 = 0.18$. Ganancia: $0.5 - 0.18 = 0.32$.

</details>

**3. (Conocer)** ¿Por qué un árbol de decisión no necesita escalar las variables?

<details>
<summary>Respuesta</summary>

Porque cada pregunta "¿es $x_j \le t$?" depende solo del orden de los valores de una variable. Si se multiplica $x_j$ por 1000, el umbral también se multiplica, pero las observaciones de cada lado son las mismas.

</details>

**4. (Elegir)** La tasa de aciertos con validación cruzada es 0.90 con profundidad 1, 0.93 con profundidad 2 y se mantiene en torno a 0.93 hasta profundidad 10. ¿Qué profundidad eliges?

<details>
<summary>Respuesta</summary>

Profundidad 2: la más pequeña con el mejor rendimiento. Más profundidad no mejora y solo añade riesgo de [[resumen/glosario/09-sobreajuste|sobreajuste]] y un árbol más difícil de interpretar.

</details>

**5. (Conocer)** ¿Qué hace el parámetro $\alpha$ en $R_\alpha(T) = R(T) + \alpha \lvert T \rvert$?

<details>
<summary>Respuesta</summary>

Castiga cada hoja del árbol. Al aumentarlo, la poda elimina más nodos y el árbol queda más pequeño y más fácil de interpretar.

</details>
