# Probabilidad y Estadística en IA

Vocabulario del curso de probabilidad y estadística aplicada a inteligencia artificial, tomado de los apuntes de Moisés Cantón Jara (OBS Business School). Los términos en español son los canónicos; el inglés aparece sólo en `_Evitar_` cuando los apuntes lo usan como sinónimo.

## Probabilidad

**Variable aleatoria**:
Función que asigna un número real a cada resultado de un experimento aleatorio.
_Evitar_: Variable estocástica

**Distribución de probabilidad**:
Descripción de los valores que puede tomar una variable aleatoria y de la probabilidad asociada a cada uno.

**Esperanza**:
Valor promedio que se espera de una variable aleatoria en un conjunto de resultados posibles. Se denota E[X].
_Evitar_: Valor esperado, media (cuando se refiere a la variable y no a una muestra)

**Varianza**:
Medida de cuánto se dispersan los valores de una variable aleatoria alrededor de su esperanza. Se denota Var(X).

**Desviación estándar**:
Raíz cuadrada positiva de la varianza. Se denota σ en poblaciones y s en muestras.

**Covarianza**:
Medida de la relación lineal entre dos variables aleatorias: positiva si tienden a crecer juntas, negativa si una crece cuando la otra decrece.

**Evento**:
Subconjunto de resultados de un experimento aleatorio, al que se le asigna una probabilidad.
_Evitar_: Suceso

**Eventos mutuamente excluyentes**:
Eventos que no pueden ocurrir al mismo tiempo.

**Eventos independientes**:
Eventos en los que la ocurrencia de uno no altera la probabilidad del otro.

**Probabilidad a priori**:
Probabilidad de un evento antes de observar nueva evidencia. En el Teorema de Bayes, P(A).

**Probabilidad a posteriori**:
Probabilidad de un evento después de observar evidencia. En el Teorema de Bayes, P(A|B).
_Evitar_: Posterior

**Probabilidad marginal**:
Probabilidad de un evento sin condicionar a otro. En el Teorema de Bayes, P(B).

**Regla de la suma**:
Para dos eventos A y B, P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Si A y B son mutuamente excluyentes, P(A ∩ B) = 0 y la regla queda P(A) + P(B).
_Nota_: Los apuntes dicen que la regla aplica a eventos mutuamente excluyentes, pero escriben la fórmula general con el término de intersección. Esta entrada usa la fórmula general como canónica, porque es verdadera para cualquier par de eventos; la versión de eventos excluyentes es un caso particular de ella. Definirla al revés haría que la fórmula general pareciera incorrecta.

**Incertidumbre**:
Falta de certeza o de predictibilidad completa sobre el resultado de un evento o experimento.

## Calidad de datos

**Exactitud**:
Grado en que los datos reflejan el fenómeno que se quiere medir. Se ve afectada por datos ruidosos, cobertura limitada del área del problema y modelos imperfectos.
_Evitar_: Precisión (en el sentido de calidad de los datos)

## Métricas de clasificación

**Precisión**:
Proporción de predicciones positivas que son realmente positivas: VP / (VP + FP). Es el mismo cálculo que el valor predictivo positivo.
_Evitar_: exactitud (en el sentido de métrica de clasificación)

**Tasa de aciertos**:
Proporción de predicciones correctas sobre el total de predicciones: (VP + VN) / (VP + FP + VN + FN). Sólo es informativa cuando las clases están balanceadas.
_Evitar_: Accuracy

## Distribuciones

**Distribución binomial**:
Distribución discreta que modela el número de éxitos en un número fijo n de ensayos independientes idénticos, cada uno con dos resultados posibles y probabilidad de éxito p.

**Distribución normal**:
Distribución continua en forma de campana, simétrica alrededor de su media μ, con desviación estándar σ.
_Evitar_: Gaussiana

**Distribución de Poisson**:
Distribución discreta que modela el número de eventos raros que ocurren en un intervalo fijo de tiempo o espacio, con tasa promedio λ.

**Distribución uniforme continua**:
Distribución continua que asigna la misma densidad, 1/(b−a), a todos los valores de un intervalo [a, b].

**Distribución uniforme discreta**:
Distribución que asigna la misma probabilidad, 1/(b−a+1), a cada entero de un conjunto finito entre a y b.

**Distribución exponencial**:
Distribución continua que modela el tiempo entre eventos sucesivos de un proceso de Poisson, con tasa λ. Su media es 1/λ.

## Información

**Entropía**:
Medida de la incertidumbre promedio de una distribución de probabilidad. Es máxima cuando todos los resultados son igualmente probables.

**Entropía cruzada**:
Medida de la diferencia entre una distribución real P y una distribución predicha Q. Minimizarla es un objetivo común al entrenar modelos de clasificación.
_Evitar_: Cross-entropy, divergencia cruzada

## Inferencia

**Hipótesis nula (H₀)**:
Afirmación inicial o de "statu quo" sobre un parámetro de la población.

**Hipótesis alternativa (Hₐ)**:
Afirmación que se quiere probar en contra de la hipótesis nula.

**Valor P**:
Probabilidad de observar un resultado tan extremo como el obtenido, o más, suponiendo que la hipótesis nula es cierta.
_Evitar_: p-value

**Estadístico t**:
Medida que compara dos tasas de conversión en términos de su error estándar, para decidir si la diferencia observada es significativa.

**Z-score**:
Número de desviaciones estándar que un valor x se aleja de la media μ: z = (x − μ) / σ.

## Clasificación

**Verdadero positivo (VP)**:
Caso positivo que el modelo predice como positivo.
_Evitar_: TP, true positive

**Verdadero negativo (VN)**:
Caso negativo que el modelo predice como negativo.
_Evitar_: TN, true negative

**Falso positivo (FP)**:
Caso negativo que el modelo predice como positivo.
_Evitar_: FP, false positive

**Falso negativo (FN)**:
Caso positivo que el modelo predice como negativo.
_Evitar_: FN, false negative

**Matriz de confusión**:
Tabla que cruza las predicciones del modelo con la realidad y muestra VP, VN, FP y FN.

**Sensibilidad**:
Proporción de verdaderos positivos entre todos los casos realmente positivos: VP / (VP + FN).
_Evitar_: Recall, True Positive Rate

**Especificidad**:
Proporción de verdaderos negativos entre todos los casos realmente negativos: VN / (VN + FP).
_Nota_: Los apuntes la etiquetan como *False Negative Rate*, y esa etiqueta es incorrecta. La tasa de falsos negativos es FN / (FN + VP) = 1 − Sensibilidad. Esta entrada usa la fórmula VN / (VN + FP), que sí define la especificidad (y es igual a 1 − FPR). Se recomienda esta fórmula porque es la que coincide con el nombre del concepto; la etiqueta de los apuntes se descarta.

**Valor predictivo positivo**:
Proporción de verdaderos positivos entre todas las predicciones positivas: VP / (VP + FP). Es la misma fórmula que Precisión.
_Evitar_: Precisión positiva, Positive Predictive Value

**Valor predictivo negativo**:
Proporción de verdaderos negativos entre todas las predicciones negativas: VN / (VN + FN).
_Evitar_: Negative Predictive Value

**F1 Score**:
Media armónica de la precisión y la sensibilidad.

**Fβ Score**:
Generalización del F1 Score que permite dar más peso a la sensibilidad (β > 1) o a la precisión (β < 1).

**Macro F1 Score**:
Promedio del F1 de cada clase, con el mismo peso para todas las clases sin importar su tamaño.

**Micro F1 Score**:
F1 calculado sumando VP, FP y FN de todas las clases antes de dividir. En clasificación multiclase de una sola etiqueta coincide con la Tasa de aciertos.

## Modelos de machine learning

**Impureza de Gini**:
Medida de la mezcla de clases en un nodo: G = 1 − Σ p_c². En problemas binarios, G = 2p(1 − p).
_Evitar_: Índice de Gini

**Ganancia de información**:
Reducción de la impureza que produce un corte: G_padre − G_corte, donde G_corte es la media de las impurezas de los hijos ponderada por el número de observaciones de cada uno.

**Árbol de decisión**:
Modelo que divide los datos con cortes sobre una variable y un umbral hasta llegar a las hojas.

**Regresión lineal**:
Modelo y = β0 + β1·x que estima los parámetros que minimizan la suma de los cuadrados de los residuos.

**Regresión logística**:
Modelo para clasificación binaria que estima p(x) = 1 / (1 + e^−(β0 + β1·x)) y se entrena con coste de entropía cruzada.

**Descenso de gradiente**:
Método iterativo que mueve los parámetros en sentido contrario al gradiente del coste: β ← β − η∇J(β).

**Tasa de aprendizaje**:
Tamaño η del paso que da el descenso de gradiente en cada iteración.

**Función de coste**:
Función que mide el error del modelo y que el entrenamiento busca minimizar.

**Sobreajuste**:
Situación en la que el modelo memoriza el ruido de los datos de entrenamiento: sesgo bajo, varianza alta y mal desempeño en datos nuevos.
_Evitar_: Overfitting

**Infraajuste**:
Situación en la que el modelo es demasiado simple para capturar el patrón: sesgo alto, varianza baja y mal desempeño tanto en entrenamiento como en datos nuevos.
_Evitar_: Underfitting

**Sesgo**:
Error de un modelo que se debe a que es demasiado simple para el patrón de los datos. Un sesgo alto lleva al infraajuste.
_Evitar_: Bias

**Varianza del modelo**:
Error de un modelo que se debe a que depende demasiado de los datos concretos de entrenamiento: cambia mucho si esos datos cambian un poco. Una varianza del modelo alta lleva al sobreajuste. No es la varianza de una variable aleatoria.
_Evitar_: Varianza (sin calificar, cuando se refiere al modelo)

**Hiperparámetro**:
Opción de un modelo que no se aprende de los datos sino que se fija antes de entrenar, como la profundidad máxima de un árbol o la constante C de una SVM.
_Evitar_: Parámetro (cuando se fija antes de entrenar)

**Regularización L1 (Lasso)**:
Término λ·Σ|β_i| que se suma al coste y tiende a poner coeficientes exactamente a cero, como selección automática de variables.

**Regularización L2 (Ridge)**:
Término λ·Σβ_i² que se suma al coste y encoge los coeficientes sin anularlos.

**Error absoluto medio (MAE)**:
Media de |y − ŷ|. Penaliza todos los residuos por igual.

**Error cuadrático medio (MSE)**:
Media de (y − ŷ)².
_Evitar_: Mean squared error

**Raíz del error cuadrático medio (RMSE)**:
Raíz cuadrada del MSE. Conserva las unidades de y.

**Error porcentual absoluto medio (MAPE)**:
100/m · Σ |(y − ŷ)/y|. Mide el error relativo.

**Coeficiente de determinación (R²)**:
Proporción de la varianza de y que explica el modelo.

**Coeficiente de correlación de Pearson (r)**:
Covarianza normalizada por las desviaciones estándar de ambas variables. r = 1 o −1 indica relación lineal perfecta; r = 0 indica ausencia de relación lineal.

**Validación cruzada k-fold**:
Promedio de k métricas obtenidas al entrenar con k − 1 particiones y validar con la restante.

**Fuga de datos**:
Uso, durante el entrenamiento, de información de los datos de validación o de prueba. Hace que las métricas parezcan mejores de lo que serán con datos nuevos.
_Evitar_: Data leakage, leakage

**Muestra bootstrap**:
Muestra del mismo tamaño que los datos originales obtenida sorteando con reemplazo, de modo que unas observaciones aparecen repetidas y otras no aparecen.
_Evitar_: Bootstrap (como sustantivo suelto)

**Random forest**:
Ensamble de árboles de decisión, cada uno entrenado con una muestra bootstrap de los datos y un subconjunto aleatorio de variables en cada corte, que clasifica por voto por mayoría de los árboles.
_Evitar_: Bosque aleatorio

**Máquina de vectores de soporte (SVM)**:
Clasificador que maximiza el margen entre clases. El margen es la distancia entre el hiperplano y los vectores de soporte, los puntos que lo delimitan.

**Curva ROC**:
Curva de la tasa de verdaderos positivos frente a la tasa de falsos positivos al variar el umbral de decisión.

**AUC**:
Área bajo la curva ROC. 0.5 equivale a azar y 1 a un clasificador perfecto.

## Preprocesamiento y reducción de dimensionalidad

**Escalado**:
Transformación que lleva las variables a rangos comparables para que ninguna domine por sus unidades. La estandarización es un caso de escalado.
_Evitar_: Normalización (cuando se refiere a cualquier escalado)

**Estandarización**:
Escalado que sustituye cada valor por su Z-score, de modo que cada variable queda con media 0 y desviación estándar 1.

**Valor atípico**:
Observación que se aleja mucho del resto de valores de su variable. Puede ser un error de medida o información real.
_Evitar_: Outlier

**Análisis de componentes principales (PCA)**:
Método de reducción de dimensionalidad que proyecta las variables sobre nuevas direcciones ortogonales, ordenadas por la varianza de los datos que recoge cada una.

**Componente principal**:
Cada una de las direcciones que obtiene el PCA: una combinación lineal de las variables originales, sin correlación con las demás componentes.

**Varianza explicada**:
Proporción de la varianza total de los datos que recoge una componente principal; sumada sobre las primeras componentes da la varianza explicada acumulada.
