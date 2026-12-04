## Umbral de decisión

**Definición.** El umbral $\tau$ convierte la probabilidad en clase: positivo si $p(x) \ge \tau$, negativo si no. `scikit-learn` usa $\tau = 0.5$ por defecto.

**Fórmula.**

$$
\hat y = \begin{cases} 1 & \text{si } p(x) \ge \tau \\ 0 & \text{si } p(x) < \tau \end{cases}
$$

**Lectura en palabras.** Un umbral alto exige más confianza para decir "positivo"; uno bajo es más generoso.

**Símbolos.**

- $\tau$: umbral de decisión.
- $\hat y$: clase predicha.

**Ejemplo del notebook.** Con $\tau$ alto sube la **precisión** y baja la **sensibilidad**; con $\tau$ bajo ocurre lo contrario. En detección de cáncer un **falso negativo** es mucho más grave que un **falso positivo**, así que conviene un umbral bajo. En un filtro antispam molesta más un falso positivo, así que conviene uno alto.

**Cuándo usar.** El **F1 Score** ayuda a elegir el umbral que equilibra precisión y sensibilidad, si ese equilibrio es lo que se busca.

**Cuándo no usar.** No dejes 0.5 por defecto cuando los dos errores tienen costes distintos: el umbral se elige con criterios de negocio, no con métricas neutras.
