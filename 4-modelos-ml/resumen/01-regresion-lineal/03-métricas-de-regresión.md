## Métricas de regresión

**Definición.** Medidas de lo lejos que quedan las predicciones $\hat y$ de los valores reales $y$. El [[resumen/glosario/14-error-cuadratico-medio|MSE]] es la que minimiza la regresión por mínimos cuadrados, pero no siempre es la más informativa.

**Fórmula.**

$$
\text{MAE} = \frac{1}{m}\sum_{i=1}^{m} \lvert y_i - \hat y_i \rvert \qquad
\text{MSE} = \frac{1}{m}\sum_{i=1}^{m} (y_i - \hat y_i)^2
$$

$$
\text{RMSE} = \sqrt{\text{MSE}} \qquad
\text{MAPE} = \frac{100}{m}\sum_{i=1}^{m} \left\lvert \frac{y_i - \hat y_i}{y_i} \right\rvert
$$

$$
R^2 = 1 - \frac{\sum_i (y_i - \hat y_i)^2}{\sum_i (y_i - \bar y)^2}
$$

**Lectura en palabras.** El [[resumen/glosario/13-error-absoluto-medio|MAE]] promedia los errores en valor absoluto. El MSE promedia sus cuadrados. El [[resumen/glosario/15-raiz-del-error-cuadratico-medio|RMSE]] es la raíz del MSE y vuelve a las unidades de $y$. El [[resumen/glosario/16-error-porcentual-absoluto-medio|MAPE]] mide el error relativo en porcentaje. El [[resumen/glosario/17-coeficiente-de-determinacion|$R^2$]] es la proporción de la varianza de $y$ que explica el modelo.

**Símbolos.**

- $\hat y_i$: predicción para la observación $i$.
- $\bar y$: media de los valores reales.
- $R^2$: coeficiente de determinación, en $(-\infty, 1]$.

**Ejemplo del apunte.** Con la recta $\hat y = 0.05 + 1.95x$ sobre $y = (2, 4, 5.8, 7.9)$: MAE $= 0.05$, MSE $= 0.00375$, RMSE $\approx 0.061$, MAPE $\approx 0.90\,\%$ y $R^2 \approx 0.999$.

**Cuándo usar.**

- MAE: cuando hay valores atípicos que no deben dominar la evaluación. Crece linealmente con el error.
- MSE o RMSE: cuando los errores grandes son especialmente graves. Crecen cuadráticamente. El RMSE se lee en las unidades de $y$.
- MAPE: cuando importa el error relativo o $y$ varía en órdenes de magnitud.
- $R^2$: para comparar con el modelo que predice siempre la media. $R^2 = 1$ es ajuste perfecto y $R^2 = 0$ equivale a predecir la media.

**Cuándo no usar.** El MAPE, si algún $y_i$ vale 0 o está cerca de 0: la división se dispara. Un $R^2$ alto en entrenamiento no garantiza que el modelo generalice: hay que medirlo con datos no vistos.
