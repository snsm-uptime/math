## Regresión

| Símbolo | Nombre en español | Significado | Segmento |
|---------|-------------------|-------------|----------|
| $y$, $y_i$ | Variable objetivo | Valor real que se quiere predecir | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $\hat y$, $\hat y_i$ | Predicción | Valor que da el modelo | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $\beta_0$ | Intercepto | Valor de $\hat y$ cuando todas las variables valen 0 | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $\beta_j$ | Coeficiente de la variable $j$ | Cambio de $\hat y$ por unidad de $x_j$, con el resto constante | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $J(\beta)$ | [[resumen/glosario/08-funcion-de-coste\|Función de coste]] | Error que el entrenamiento minimiza | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $\nabla J(\beta)$ | Gradiente del coste | Dirección en la que el coste crece más | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $\eta$, $\alpha$ | [[resumen/glosario/07-tasa-de-aprendizaje\|Tasa de aprendizaje]] | Tamaño del paso del descenso de gradiente | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]], [[resumen/03-regresion-logistica/03-regresion-logistica\|03]] |
| $X$, $X^\top$ | Matriz de variables y su traspuesta | Una fila por observación, una columna por variable | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $m$ | Número de observaciones | Tamaño del conjunto | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $R^2$ | [[resumen/glosario/17-coeficiente-de-determinacion\|Coeficiente de determinación]] | Proporción de la varianza de $y$ explicada | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $r$ | [[resumen/glosario/18-coeficiente-de-correlacion-de-pearson\|Coeficiente de correlación de Pearson]] | Fuerza y sentido de la relación lineal, en $[-1, 1]$ | [[resumen/01-regresion-lineal/01-regresion-lineal\|01]] |
| $\lambda$ | Intensidad de la regularización | Peso de la penalización de los coeficientes | [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion\|02]] |
| $k$ | Número de pliegues | Particiones de la [[resumen/glosario/19-validacion-cruzada-k-fold\|validación cruzada]] | [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion\|02]] |
| $d$ | Grado del polinomio | Potencia más alta de la regresión polinomial | [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion\|02]] |
