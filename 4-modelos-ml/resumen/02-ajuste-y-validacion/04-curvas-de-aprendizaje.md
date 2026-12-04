## Curvas de aprendizaje

**Definición.** Gráfica de la métrica en entrenamiento y en validación a medida que crece el tamaño del conjunto de entrenamiento. Diagnostica [[resumen/glosario/10-infraajuste|infraajuste]] o [[resumen/glosario/09-sobreajuste|sobreajuste]] aunque no se pueda dibujar el ajuste.

**Fórmula.** Para tamaños $m_1 < m_2 < \dots < m_T$ se entrena con los primeros $m_t$ ejemplos y se calculan dos valores:

$$
\text{score}_{\text{train}}(m_t) \qquad \text{score}_{\text{val}}(m_t)
$$

**Lectura en palabras.** Se dibujan las dos métricas en función del tamaño $m_t$ y se mira hacia dónde convergen y cuánta distancia queda entre ellas.

**Símbolos.**

- $m_t$: tamaño del conjunto de entrenamiento en el paso $t$.
- $\text{score}_{\text{train}}$, $\text{score}_{\text{val}}$: métrica en entrenamiento y en validación.

**Ejemplo del notebook.** Con grado 1, las dos curvas convergen pronto a un $R^2$ bajo: sesgo alto. Con grado 15, el entrenamiento queda muy alto y la validación bastante por debajo, y la brecha se cierra al añadir datos: varianza alta.

**Cuándo usar.** Para decidir dónde invertir el siguiente esfuerzo. Si hay sesgo alto, más datos no ayudan: hace falta un modelo más expresivo (más variables, mayor grado, menos regularización). Si hay varianza alta, más datos sí ayudan, igual que más regularización o un modelo más simple. En `scikit-learn`: `learning_curve`.

**Cuándo no usar.** Con muy pocos datos: cada punto de la curva se entrena con un subconjunto aún más pequeño y la gráfica es ruido.
