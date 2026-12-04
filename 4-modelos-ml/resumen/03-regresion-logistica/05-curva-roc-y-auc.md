## Curva ROC y AUC

**Definición.** La [[resumen/glosario/21-curva-roc|curva ROC]] dibuja, para cada umbral posible, la tasa de verdaderos positivos frente a la tasa de falsos positivos. La [[resumen/glosario/22-auc|AUC]] es el área bajo esa curva y la resume en un número.

**Fórmula.**

$$
\text{TPR} = \frac{\text{VP}}{\text{VP} + \text{FN}} \qquad \text{FPR} = \frac{\text{FP}}{\text{FP} + \text{VN}}
$$

**Lectura en palabras.** TPR es la fracción de positivos reales que el modelo detecta (la **sensibilidad**). FPR es la fracción de negativos reales que marca por error como positivos. Cada umbral da un punto (FPR, TPR); unidos forman la curva.

**Símbolos.**

- VP, FN, FP, VN: verdaderos positivos, falsos negativos, falsos positivos y verdaderos negativos.
- TPR: tasa de verdaderos positivos. FPR: tasa de falsos positivos.

**Ejemplo.** Un umbral muy alto deja el punto en $(0, 0)$; uno muy bajo, en $(1, 1)$. El modelo ideal pasa por $(0, 1)$. La diagonal es un clasificador al azar. AUC $= 1$: perfecto. AUC $= 0.5$: azar. AUC $< 0.5$: peor que el azar, a menudo porque las clases están invertidas.

**Cuándo usar.** Para comparar modelos de forma global, antes de decidir el umbral de operación: la AUC no depende del umbral elegido.

**Cuándo no usar.** Para fijar el umbral final: la AUC resume todos los umbrales y no dice cuál usar.
