¡Hola a todos!

Al igual que para las actividades anteriores, aprovecho este post para concretar qué se espera de esta última actividad del módulo. Aquí el objetivo no es simplemente "resolver el ejercicio", sino que entendáis de verdad el flujo de trabajo de un problema de Machine Learning y, sobre todo, que sepáis justificar cada decisión que toméis.

Un poco de contexto sobre el dataset

El archivo galaxy_zoo2_trimmed.csv es un subconjunto del proyecto Galaxy Zoo, una iniciativa de ciencia ciudadana en la que miles de voluntarios clasifican visualmente galaxias fotografiadas por telescopios. Cada fila del dataset representa una galaxia.

La variable objetivo (target) indica la morfología de la galaxia y toma dos valores: spiral (galaxia espiral) o elliptical (galaxia elíptica). Las variables descriptivas son propiedades observacionales reales medidas por el telescopio (SDSS): recogen el brillo (magnitudes en cinco bandas), el tamaño (radios de la galaxia), la forma (índice de concentración y relación de ejes) y el color de cada galaxia.

Qué se espera de la actividad, fase por fase

El ejercicio recorre el flujo completo de un problema aplicado a un caso real. Estos son los puntos clave de cada fase.

Carga de datos
Cargad el archivo con pandas y echad un primer vistazo a su estructura (head, info, shape).

Análisis exploratorio (EDA)
Empezad por la distribución del target: ¿están equilibradas las clases? La respuesta condicionará decisiones posteriores, así que miradlo antes que nada.
Estudiad las relaciones entre las variables descriptivas con la matriz de correlación y un mapa de calor: ¿hay redundancia entre ellas?
Mirad cómo se distribuye cada variable por clase (boxplots, diagramas de dispersión con hue=target): ¿cuáles separan bien las clases y cuáles no?
Herramientas recomendadas: df.describe(), df.corr() con sns.heatmap(), histogramas, boxplots por clase y diagramas de dispersión.

Preprocesamiento
Escalado de variables. Decidid si es necesario y justificadlo en función de los modelos que vayáis a usar.
Tratamiento de valores atípicos. Antes de eliminar nada, preguntaos si se trata de un error de medida o de información real.
Selección de variables y codificación del target (LabelEncoder o equivalente).

Reducción de dimensionalidad (PCA)
Aplicad PCA y analizad la varianza explicada por cada componente.
Comparad los resultados con y sin PCA. Preguntaos qué problema concreto pretende resolver PCA aquí y si merece la pena aplicarlo, teniendo en cuenta tanto el rendimiento como lo que se gana o se pierde por el camino. Lo que se evalúa no es que PCA mejore el modelo, sino que sepáis explicar por qué ayuda (o por qué no).

Selección y entrenamiento del modelo
Justificad la elección a partir del comportamiento de los datos y, ante la duda, entrenad varios y comparad. La complejidad de un modelo debe estar justificada por los datos, no elegida por defecto.

Evaluación y reflexión
Elegid y justificad métricas de evaluación adecuadas al problema.
Cerrad con una reflexión breve sobre: si el modelo elegido ha resultado apropiado, qué papel ha jugado PCA en este problema concreto, y si convendría ajustar parámetros o explorar otro enfoque.

Sobre la nota

Antes de finalizar, me gustaría indicar que la nota de este ejercicio no depende de obtener el mejor accuracy o R^2 posible, sino de la calidad del razonamiento: justificar bien por qué elegís un modelo u otro, por qué PCA ayuda (o no), y qué os están diciendo realmente las métricas. Una métrica más modesta que entendéis y sabéis explicar vale más que una excelente de la que no sabríais decir de dónde sale.

¡Mucho ánimo!

Saludos,
Moisés
