# Feature Specification: Actividad 4 — clasificación de galaxias por morfología, fase por fase y justificada

**Feature Branch**: `003-act4-clasificacion-galaxias`

**Created**: 2026-12-03

**Status**: Draft

**Input**: User description: "based on the files from @code/act4/assets/ update @code/act4/act4.ipynb with the process, per phase and with justification (in spanish), follow instructions at @code/act4/assets/comentario-profesor.md"

## Contexto y público

La actividad 4 del módulo "Fundamentos de Matemáticas — Modelos de Machine Learning" (Moisés Cantón Jara, OBS Business School) pide clasificar galaxias del proyecto Galaxy Zoo como `spiral` o `elliptical` a partir de propiedades observacionales del SDSS. Las fuentes están en `code/act4/assets/`:

- `420-Modelos-de-Machine-Learning.pdf`: enunciado con siete fases (carga, EDA, preprocesamiento, PCA, modelado, evaluación, conclusión).
- `comentario-profesor.md`: qué se espera en cada fase. La nota depende de la calidad del razonamiento, no de obtener la mejor métrica.
- `galaxy_zoo2_trimmed.csv`: 11 787 galaxias, 13 variables descriptivas (magnitudes `petromag_u/g/r/i/z`, radios `petror50_r` y `petror90_r`, `concentration`, relación de ejes `devab_r` y colores `u_g`, `g_r`, `r_i`, `i_z`) y la variable `target`. No hay valores faltantes. Las clases están desbalanceadas: 9 404 elípticas (≈ 80 %) y 2 383 espirales (≈ 20 %).

El entregable es el notebook `code/act4/act4.ipynb`, hoy vacío, que debe recorrer el flujo completo en español y justificar cada decisión. El lector es el profesor que lo corrige.

## Clarifications

### Session 2026-12-03

- Q: ¿Qué métrica decide el modelo final al comparar candidatos en validación cruzada? → A: No se fija de antemano: el notebook elige la métrica principal según lo que muestran los datos (`galaxy_zoo2_trimmed.csv`) y lo que pide el enunciado (fase 6.a), y lo justifica.
- Q: ¿Cuánto debe explicar el notebook la matemática de cada método y métrica? → A: Fórmulas de todos los métodos y métricas usados, con la lectura de cada símbolo (estilo de los notebooks de resumen del repositorio).
- Q: ¿Se añaden a `GLOSSARY.md` los términos que el notebook necesita y aún no tiene? → A: Sí, durante la planificación y antes de escribir el notebook, mediante `domain-modeling`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Flujo completo ejecutable de principio a fin (Priority: P1)

El profesor abre el notebook y lo ejecuta de arriba abajo. Cada una de las siete fases del enunciado aparece como sección propia, en el mismo orden, con su código, sus resultados y su texto explicativo en español. La ejecución termina sin errores y produce un modelo final evaluado.

**Why this priority**: sin un flujo completo y ejecutable no hay entrega; las demás historias se apoyan en él.

**Independent Test**: reiniciar el kernel y ejecutar todas las celdas; comprobar que no hay errores y que aparecen las siete secciones con sus resultados.

**Acceptance Scenarios**:

1. **Given** el notebook y el CSV en `code/act4/assets/`, **When** se ejecutan todas las celdas desde un kernel limpio, **Then** terminan sin errores y cada celda muestra su salida.
2. **Given** el enunciado con siete fases, **When** se revisa el índice del notebook, **Then** cada fase y cada subapartado del enunciado (1.a a 7.c) tiene un encabezado identificable.

---

### User Story 2 - Cada decisión justificada con los datos (Priority: P1)

En cada fase el profesor encuentra no sólo qué se hizo, sino por qué: la decisión se apoya en un resultado visible del propio notebook (una tabla, un gráfico, una métrica) y no en una costumbre. Esto cubre el desbalance de clases, la redundancia entre variables, el escalado, los valores atípicos, la selección de variables, la codificación del target, el uso o no de PCA, la elección de modelos y la elección de métricas.

**Why this priority**: el comentario del profesor dice que la nota depende de la calidad del razonamiento; es el criterio de evaluación.

**Independent Test**: para cada decisión listada en los requisitos, localizar el texto que la justifica y el resultado del notebook al que remite.

**Acceptance Scenarios**:

1. **Given** la fase de EDA, **When** se lee la conclusión sobre el target, **Then** indica la proporción de cada clase y qué decisiones posteriores condiciona (partición estratificada, métricas).
2. **Given** la fase de preprocesamiento, **When** se lee la decisión sobre valores atípicos, **Then** distingue entre error de medida e información real antes de eliminar o conservar observaciones.
3. **Given** la fase de modelado, **When** se lee por qué se eligió el modelo final, **Then** la razón cita el comportamiento de los datos y la comparación de métricas, y justifica la complejidad del modelo.

---

### User Story 3 - PCA analizado, no sólo aplicado (Priority: P2)

El profesor ve la varianza explicada por componente y acumulada, una comparación del mismo modelo con y sin PCA, y una explicación de qué problema concreto pretende resolver PCA aquí (redundancia entre magnitudes y colores), qué se gana y qué se pierde (interpretabilidad), y si merece la pena.

**Why this priority**: el profesor lo destaca como punto evaluado por separado: no importa que PCA mejore, sino saber explicar por qué ayuda o no.

**Independent Test**: comprobar que existe una tabla de comparación con y sin PCA para los mismos modelos, con las mismas métricas y la misma partición, y un párrafo de interpretación.

**Acceptance Scenarios**:

1. **Given** las variables escaladas, **When** se aplica PCA, **Then** se muestra la varianza explicada por componente y la acumulada, y se justifica el número de componentes retenidos.
2. **Given** los modelos entrenados con y sin PCA, **When** se comparan, **Then** la conclusión explica la diferencia (o su ausencia) en función de los datos y del tipo de modelo.

---

### User Story 4 - Reflexión final honesta (Priority: P3)

El notebook cierra con una conclusión breve que compara los modelos, justifica el modelo final, discute el papel de PCA y la interpretabilidad, y propone si conviene ajustar parámetros o explorar otro enfoque.

**Why this priority**: es la fase 7 del enunciado y el cierre que pide el profesor, pero depende de las fases anteriores.

**Independent Test**: leer la sección de conclusión y verificar que responde a 7.a, 7.b y 7.c con cifras del propio notebook.

**Acceptance Scenarios**:

1. **Given** los resultados de evaluación, **When** se lee la conclusión, **Then** cada afirmación numérica coincide con una salida del notebook.

---

### Edge Cases

- Las magnitudes y los colores son combinaciones lineales entre sí (`u_g = petromag_u − petromag_g`, etc.): el notebook debe detectarlo y decidir qué hacer con esa redundancia.
- Desbalance 80/20: un clasificador que siempre diga "elíptica" obtiene una tasa de aciertos cercana al 80 %; el notebook debe mostrar esta referencia para que las métricas se lean en contexto.
- Valores extremos en radios o magnitudes pueden ser galaxias reales muy grandes o brillantes; eliminarlos sin análisis sesgaría el modelo.
- Los modelos basados en árboles no necesitan escalado y los basados en distancias o en coeficientes sí; la decisión de escalar debe ser coherente con cada modelo.
- La partición de evaluación debe fijarse con una semilla para que las cifras citadas en el texto se reproduzcan al volver a ejecutar.

## Requirements *(mandatory)*

### Functional Requirements

**Estructura y forma**

- **FR-001**: El notebook MUST estar en `code/act4/act4.ipynb` y escribirse en español, usando los términos canónicos de `GLOSSARY.md` (por ejemplo "tasa de aciertos", "sensibilidad", "precisión", "sobreajuste") y no los listados en `_Evitar_`.
- **FR-002**: El notebook MUST seguir las siete fases del enunciado en su orden, con un encabezado por fase y por subapartado (1.a … 7.c).
- **FR-003**: Cada fase MUST cerrar con un bloque de texto de conclusión que enuncie la decisión tomada y su justificación, remitiendo a un resultado visible del notebook.
- **FR-004**: El notebook MUST ejecutarse de principio a fin desde un kernel limpio sin errores y con resultados reproducibles (semilla fija).
- **FR-025**: Cada método y métrica usados (escalado, PCA, regresión logística, árbol de decisión, random forest, SVM, validación cruzada k-fold y cada métrica de evaluación) MUST presentarse con su fórmula en LaTeX y la lectura de cada símbolo con su nombre canónico de `GLOSSARY.md`, junto a la fase donde se usa por primera vez (los modelos y las métricas pueden definirse en 5.a y 6.a con referencia desde su primer uso en 4.c).
- **FR-026**: Antes de escribir el notebook, los términos que usa y que faltan en `GLOSSARY.md` (al menos análisis de componentes principales (PCA), componente principal, varianza explicada, escalado, valor atípico y random forest) MUST añadirse al glosario mediante `domain-modeling`; el notebook usa después esos nombres canónicos.
- **FR-005**: El notebook MUST leer el CSV desde `code/act4/assets/` con una ruta relativa al propio notebook.

**1. Carga de datos**

- **FR-006**: MUST cargar el dataset y mostrar su estructura (primeras filas, tipos, dimensiones) y comprobar valores faltantes y duplicados.

**2. Análisis exploratorio**

- **FR-007**: MUST analizar primero la distribución del target (conteos y proporciones, con gráfico) y concluir si las clases están balanceadas y qué decisiones condiciona.
- **FR-008**: MUST mostrar estadísticos descriptivos, la matriz de correlación con mapa de calor, e identificar grupos de variables redundantes.
- **FR-009**: MUST mostrar la distribución de cada variable por clase (histogramas o boxplots por clase y al menos un diagrama de dispersión coloreado por target) y concluir qué variables separan bien las clases y cuáles no.

**3. Preprocesamiento**

- **FR-010**: MUST decidir y justificar el escalado de variables según los modelos que se vayan a usar.
- **FR-011**: MUST detectar valores atípicos con un criterio explícito, cuantificarlos y justificar si se conservan, recortan o eliminan, distinguiendo error de medida de información real.
- **FR-012**: MUST decidir y justificar qué variables se usan, apoyándose en la redundancia y la capacidad de separación vistas en el EDA.
- **FR-013**: MUST codificar el target numéricamente, indicar qué clase queda como positiva y justificarlo.
- **FR-014**: MUST separar datos de entrenamiento y de prueba de forma estratificada antes de ajustar cualquier transformación, para que el escalado y PCA se ajusten sólo con entrenamiento.

**4. Reducción de dimensionalidad**

- **FR-015**: MUST aplicar PCA sobre variables escaladas y mostrar la varianza explicada por componente y la acumulada, justificando el número de componentes retenidos.
- **FR-016**: MUST comparar los mismos modelos con y sin PCA, con las mismas métricas y la misma partición, y explicar qué problema resuelve PCA aquí, qué se gana y qué se pierde (rendimiento e interpretabilidad).

**5. Modelado**

- **FR-017**: MUST analizar qué modelos de clasificación estudiados en el curso son adecuados (regresión logística, árbol de decisión, ensambles como random forest, SVM) y justificar cada uno según el comportamiento de los datos.
- **FR-018**: MUST entrenar y evaluar al menos tres modelos de clasificación distintos, incluido al menos uno simple e interpretable, y una referencia trivial (predecir siempre la clase mayoritaria).
- **FR-019**: MUST usar validación cruzada k-fold estratificada en entrenamiento para comparar modelos y vigilar sobreajuste (comparando métricas de entrenamiento y validación).
- **FR-020**: MUST seleccionar un modelo final con la métrica principal elegida en FR-021, justificando que su complejidad la piden los datos y no se elige por defecto.

**6. Evaluación**

- **FR-021**: MUST elegir la métrica principal de selección a partir de lo que muestra el EDA (proporción de clases, coste de cada tipo de error) y de lo que pide el enunciado (6.a), no de una preferencia previa. Debe justificarla frente a las alternativas (sensibilidad, especificidad, precisión, F1 Score, macro F1 Score, AUC) y explicar por qué la tasa de aciertos sola no basta con un desbalance 80/20.
- **FR-022**: MUST evaluar el modelo final en el conjunto de prueba una sola vez, mostrando la matriz de confusión y la curva ROC, e interpretar qué dicen las métricas sobre los errores (qué clase se confunde más).

**7. Conclusión**

- **FR-023**: MUST incluir una tabla comparativa de todos los modelos en sus tres variantes (seleccionadas sin PCA, 13 sin PCA, con PCA) y una reflexión breve que responda a 7.a, 7.b y 7.c: si el modelo elegido fue apropiado, qué papel jugó PCA y la interpretabilidad, y si convendría ajustar parámetros u otro enfoque.
- **FR-024**: Toda cifra citada en el texto MUST coincidir con una salida del notebook.

### Key Entities

- **Galaxia**: una fila del dataset; tiene 13 propiedades observacionales y una morfología (`target`).
- **Variable descriptiva**: propiedad medida por el SDSS, agrupada en brillo (magnitudes), tamaño (radios), forma (concentración, relación de ejes) y color (diferencias de magnitudes).
- **Modelo candidato**: clasificador entrenado con o sin PCA, con sus métricas de validación cruzada.
- **Modelo final**: el candidato elegido, evaluado una vez en prueba.
- **Decisión justificada**: par (decisión, evidencia del notebook) que aparece al final de cada fase.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: El notebook se ejecuta completo desde un kernel limpio con 0 errores.
- **SC-002**: Los 17 subapartados del enunciado (1.a a 7.c, contando 3.a.i–iii por separado) tienen sección propia con contenido.
- **SC-003**: Las 7 fases terminan con una conclusión que nombra la decisión y la evidencia que la sostiene.
- **SC-004**: Las decisiones que pide el profesor (balance de clases, redundancia, escalado, valores atípicos, selección de variables, codificación del target, PCA, elección de modelo, elección de métricas) tienen cada una al menos un párrafo de justificación: 9 de 9.
- **SC-005**: Se comparan al menos 3 modelos más la referencia trivial, cada uno en las tres variantes (seleccionadas sin PCA, 13 sin PCA, con PCA), en una única tabla.
- **SC-006**: El 100 % de las cifras citadas en el texto coinciden con las salidas del notebook.
- **SC-007**: Un lector que sólo lea los bloques de texto puede reconstruir qué se hizo y por qué en cada fase sin leer el código.
- **SC-008**: El 100 % de los métodos y métricas usados tienen fórmula y lectura de símbolos en el notebook.

## Assumptions

- La clase positiva es `spiral` (la minoritaria), porque es la que más fácil se pierde con un desbalance 80/20 y es la que interesa detectar; se justifica en el notebook.
- Se usan los modelos de clasificación del curso (`4-modelos-ml/resumen/`): regresión logística, árbol de decisión, random forest y SVM. No se incluyen redes neuronales ni modelos fuera del temario.
- No se aplican técnicas de remuestreo (sobremuestreo o submuestreo) por defecto; el desbalance se trata con partición estratificada, métricas adecuadas y, si se justifica, pesos de clase.
- El ajuste de hiperparámetros es ligero (rejilla pequeña); la nota no depende de maximizar la métrica.
- El entorno tiene Python con pandas, matplotlib, seaborn y scikit-learn, como en las actividades anteriores.
- El notebook se entrega ejecutado, con sus salidas guardadas.
- Los ficheros de `code/act4/assets/` no se modifican.
- `GLOSSARY.md` sólo se amplía (FR-026); no se cambian términos existentes.
