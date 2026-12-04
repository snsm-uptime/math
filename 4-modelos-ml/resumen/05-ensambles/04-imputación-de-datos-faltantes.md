## Imputación de datos faltantes

**Definición.** Imputar es rellenar los valores faltantes (`NaN`) con un valor estimado. Los modelos de `scikit-learn` no aceptan `NaN`, y descartar filas casi siempre pierde demasiados datos.

**Mecanismos de ausencia.**

- **MCAR** (*Missing Completely At Random*): falta con la misma probabilidad en cualquier observación.
- **MAR** (*Missing At Random*): la probabilidad de que falte depende de otras variables observadas.
- **MNAR** (*Missing Not At Random*): depende del propio valor faltante, como los ingresos altos que no se declaran. Es el caso más difícil.

**Estrategias.**

- Media: datos numéricos MCAR; sensible a valores atípicos.
- Mediana: más robusta a valores atípicos y a distribuciones sesgadas.
- Moda: variables categóricas.
- Valor constante (`"Desconocido"`, $-1$): cuando la ausencia tiene significado propio.
- Modelos (k-NN, regresión, árboles): recomendados para MAR o MNAR, con mayor coste.

**Ejemplo del notebook (churn de telecomunicaciones).** Los `NaN` se concentran en `Feature_12` y se reparten por todo el dataset. Un pipeline con imputación por mediana y Random Forest da una tasa de aciertos alta; la matriz de confusión muestra después qué errores comete, porque no cuesta lo mismo perder a un cliente que se iba a ir que marcar a uno fiel.

**Cuándo usar.** `SimpleImputer` o `KNNImputer` dentro de un `Pipeline`, para aplicar la misma imputación en entrenamiento y en predicción. Trata la estrategia como un hiperparámetro y elígela con validación cruzada.

**Cuándo no usar.** Si una columna tiene más del 40-50 % de `NaN`: suele ser mejor eliminarla. Con datos MNAR, una imputación ingenua sesga el modelo.
