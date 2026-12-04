## Cuándo usar cada modelo

**Definición.** Guía para elegir entre los modelos del tema según el tipo de problema y los datos.

**Primero, el tipo de problema** (diagrama de `assets/how-to-choose-your-regression-model.png`):

1. ¿El objetivo es una clase binaria? [[resumen/glosario/05-regresion-logistica|Regresión logística]].
2. ¿Es un número y la relación es lineal? [[resumen/glosario/04-regresion-lineal|Regresión lineal]].
3. ¿La relación es curva? Regresión polinomial.
4. ¿Hay muchas variables o multicolinealidad? Lasso o Ridge.

**Después, el modelo** (tabla del notebook 410.2):

| Modelo | Idea | Cuándo usar | Limitación |
|--------|------|-------------|------------|
| Regresión lineal, Ridge, Lasso | Combinación lineal de las variables | Relación aproximadamente lineal; interesa el efecto de cada variable | No capta relaciones muy no lineales |
| Regresión polinomial | Lineal con potencias de $x$ | Curvatura suave | Sobreajusta al subir el grado |
| Regresión logística | Probabilidad con una sigmoide | Clasificación binaria con probabilidad | Frontera lineal |
| Árbol de decisión | Reglas "si…, entonces…" | Datos tabulares; decisiones explicables | Memoriza si no se limita la profundidad |
| Random Forest | Muchos árboles en paralelo | Problemas tabulares complejos con poco ajuste | Menos interpretable |
| Gradient Boosting | Árboles en serie que corrigen errores | Máxima precisión en datos tabulares | Más hiperparámetros y entrenamiento más lento |
| SVM lineal | Frontera lineal de margen máximo | Separación casi lineal; datos pequeños o medianos | Pierde eficiencia con muchos datos |
| SVM con kernel RBF | Fronteras curvas y flexibles | Clases con formas complejas | Coste alto en datos grandes |

**Ejemplo del notebook (diabetes).** Regresión lineal, Ridge y Lasso con `alpha = 0.1` dan $R^2 \approx 0.48$; con `alpha = 1.0` empeoran; el polinomio de grado 2 sobreajusta. Se entrega la regresión lineal (o una Ridge o Lasso suave): rinde igual, generaliza y se interpreta fácil.

**Cuándo usar.** Empieza siempre por un modelo de referencia sencillo, evaluado con datos no vistos, y pasa a uno más complejo solo si mejora en validación.

**Cuándo no usar.** No elijas por la métrica de entrenamiento: el mejor modelo equilibra ajuste, complejidad y capacidad de generalización.
