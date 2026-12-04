## Boosting y stacking

**Definición.** Las otras dos familias de ensambles. El boosting entrena modelos en serie y da más peso en cada iteración a las observaciones que el modelo anterior clasificó mal. El stacking entrena modelos de tipos distintos y un metamodelo que aprende a combinar sus predicciones.

**Lectura en palabras.** Bagging promedia modelos independientes entrenados en paralelo. Boosting construye cada árbol para corregir los errores de los anteriores.

**Ejemplo del notebook.** Sobre dígitos manuscritos (`load_digits`), Gradient Boosting y Random Forest dan resultados muy parecidos y superan claramente a un árbol simple. Algoritmos de boosting: AdaBoost, Gradient Boosting Machines (GBM), XGBoost y LightGBM.

**Cuándo usar.** Gradient Boosting, cuando se busca la mayor precisión posible en datos tabulares.

**Cuándo no usar.** Sin tiempo para ajustar hiperparámetros: el boosting es más sensible que Random Forest a `learning_rate`, `n_estimators` y `max_depth`, y tarda más en entrenar.
