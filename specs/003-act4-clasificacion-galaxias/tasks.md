---

description: "Task list for Actividad 4 — clasificación de galaxias"
---

# Tasks: Actividad 4 — clasificación de galaxias por morfología

**Input**: Design documents from `specs/003-act4-clasificacion-galaxias/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/notebook-structure.md, quickstart.md

**Tests**: la spec no pide tests automatizados; la validación es la ejecución completa y las comprobaciones de [quickstart.md](quickstart.md) (fase final).

**Organization**: tareas agrupadas por historia de usuario. Casi todo vive en un único fichero (`code/act4/act4.ipynb`), así que hay pocas tareas paralelizables: sólo las que tocan ficheros distintos.

**Convenciones para todas las tareas del notebook**:
- Encabezados y orden exactos de [contracts/notebook-structure.md](contracts/notebook-structure.md).
- Texto en español con los términos canónicos de `GLOSSARY.md`; nunca los de `_Evitar_` (p. ej. "tasa de aciertos", no "accuracy").
- Toda cifra citada en markdown debe salir de una salida visible del notebook (FR-024); si cambia la salida, se actualiza el texto.
- Los criterios de decisión están en [research.md](research.md) (D1–D11); el notebook aplica el criterio y decide con sus propias salidas.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: entorno y vocabulario listos antes de escribir el notebook

- [X] T001 Instalar seaborn en el entorno del repositorio con `.venv/bin/pip install seaborn` y comprobar `import seaborn` (research.md D11)
- [X] T002 [P] Añadir a `GLOSSARY.md`, invocando la skill `domain-modeling` (nunca editando a mano), los términos: análisis de componentes principales (PCA), componente principal, varianza explicada, escalado (término general; la estandarización es el escalado con Z-score, que ya existe en el glosario: relacionarlos, no duplicarlos), valor atípico y random forest, con definición y `_Evitar_` cuando proceda (FR-026, research.md D10)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: esqueleto del notebook que todas las historias completan

**⚠️ CRITICAL**: ninguna historia empieza hasta terminar esta fase

- [X] T003 Reescribir `code/act4/act4.ipynb` (hoy vacío) como notebook nbformat 4 con kernel `python3` que contiene el título y todos los encabezados `##` y `###` del contrato, en orden, con una celda markdown vacía de conclusión al final de cada sección `## 1`–`## 7`
- [X] T004 Añadir en la sección `## 0. Preparación` de `code/act4/act4.ipynb` la celda de imports (pandas, numpy, matplotlib, seaborn, scikit-learn), `RANDOM_STATE = 42`, la ruta relativa `assets/galaxy_zoo2_trimmed.csv` y una comprobación que lanza `FileNotFoundError` con la ruta esperada si falta el CSV, y las funciones `construir_modelos()` (regresión logística, árbol de decisión, random forest, SVM con `random_state=RANDOM_STATE`), `construir_pipeline(clf, variante)` (escalado → [PCA] → clasificador, con las etiquetas de variante del contrato) y `evaluar(pipeline, X, y)` (`cross_validate` con `StratifiedKFold(5, shuffle=True, random_state=RANDOM_STATE)`, varias métricas, `return_train_score=True`, media y desviación de entrenamiento y validación) (research.md D6)

**Checkpoint**: el notebook se ejecuta sin error y muestra la estructura completa

---

## Phase 3: User Story 1 - Flujo completo ejecutable de principio a fin (Priority: P1) 🎯 MVP

**Goal**: código y salidas de las siete fases, de la carga a la evaluación del modelo final

**Independent Test**: `jupyter nbconvert --to notebook --execute --inplace` desde `code/act4/` termina sin errores y cada subapartado tiene salidas (quickstart.md §1)

- [X] T005 [US1] Fase 1.a en `code/act4/act4.ipynb`: cargar el CSV y mostrar `head()`, `info()`, `shape`, conteo de faltantes y de duplicados (FR-006)
- [X] T006 [US1] Fase 1.a en `code/act4/act4.ipynb`: validar las reglas de data-model.md para `Galaxia.petror50_r`, `Galaxia.petror90_r`, `Galaxia.devab_r` y `Galaxia.target`, mostrando cuántas filas incumplen cada una
- [X] T007 [US1] Fase 2.a en `code/act4/act4.ipynb`: conteos y proporciones de `target` con gráfico de barras, antes que cualquier otro análisis; a continuación, calcular la tasa de aciertos de la referencia trivial a partir de las proporciones y fijar `METRICA_PRINCIPAL` en una celda de código con el criterio de research.md D2, precedida de una celda breve "Métrica principal (justificación completa en 6.a)" (FR-007, FR-021)
- [X] T008 [US1] Fase 2.b en `code/act4/act4.ipynb`: `describe()` por variable, boxplots o histogramas de las 13 variables por clase, medianas por clase y al menos un diagrama de dispersión coloreado por `target` (p. ej. `concentration` frente a `g_r`) (FR-009)
- [X] T009 [US1] Fase 2.c en `code/act4/act4.ipynb`: matriz de correlación con `sns.heatmap`, lista de pares con |r| > 0,9, rango de la matriz de variables y comprobación de las relaciones exactas de data-model.md para `Galaxia.u_g`, `Galaxia.g_r`, `Galaxia.r_i`, `Galaxia.i_z` y `Galaxia.concentration` (FR-008, research.md D3)
- [X] T010 [US1] Inicio de la sección 3 en `code/act4/act4.ipynb`: codificar `target` según data-model.md `Galaxia.target` (`spiral` = 1) con `LabelEncoder`, mostrando el mapeo, y partir 80/20 estratificado con `RANDOM_STATE` mostrando las proporciones de clase en cada parte (FR-013, FR-014, research.md D1, D6)
- [X] T011 [US1] Fase 3.a.i en `code/act4/act4.ipynb`: mostrar las escalas de las variables (desviaciones estándar y rangos de entrenamiento) que motivan la estandarización y construir los pipelines con `StandardScaler` (FR-010, research.md D5)
- [X] T012 [US1] Fase 3.a.ii en `code/act4/act4.ipynb`: contar valores atípicos por la regla IQR por variable y por fila en entrenamiento, compararlos con los límites físicos de data-model.md (`Galaxia.petror50_r`, `Galaxia.petror90_r`, `Galaxia.devab_r`) y aplicar el criterio de research.md D4 (FR-011)
- [X] T013 [US1] Fase 3.a.iii en `code/act4/act4.ipynb`: aplicar el criterio de research.md D3 recalculando sobre `X_train` las correlaciones y las medianas por clase que usa la decisión (T008 y T009 son EDA descriptivo del dataset completo), para que la prueba no influya en la selección, y definir `VARS_SELECCIONADAS`, mostrando qué variables se eliminan y por qué (FR-012)
- [X] T014 [US1] Fase 4.a y 4.b en `code/act4/act4.ipynb`: ajustar PCA sobre las 13 variables escaladas de entrenamiento, mostrar tabla y gráfico de varianza explicada por componente y acumulada, y fijar `K_PCA` con el criterio de research.md D7 (FR-015)
- [X] T015 [US1] Fase 4.c en `code/act4/act4.ipynb`: evaluar con `evaluar` los modelos de `construir_modelos()` en las 3 variantes (`"seleccionadas sin PCA"` con `VARS_SELECCIONADAS`, `"13 sin PCA"` y `"con PCA"` con `K_PCA`) y reunirlos en la tabla comparativa en formato largo (columnas `modelo`, `variante`, métricas) (FR-016, FR-018, FR-019, research.md D7, D8)
- [X] T016 [US1] Fase 5.b en `code/act4/act4.ipynb`: recordar `METRICA_PRINCIPAL` (fijada en T007), evaluar la referencia trivial con `evaluar` y añadirla a la tabla de T015 como fila "Referencia (clase mayoritaria)", y mostrar la tabla con la diferencia entrenamiento − validación por modelo y variante (FR-018, FR-019, research.md D8)
- [X] T017 [US1] Fase 5.b en `code/act4/act4.ipynb`: si en T015 la sensibilidad de `spiral` en validación es menor que 0,70 o más de 0,15 por debajo de la especificidad en algún modelo, añadir como modelos con nombre propio (p. ej. "Regresión logística (pesos balanceados)") las versiones con `class_weight="balanced"`, evaluadas en las 3 variantes; si no, dejar la celda que muestra por qué no hace falta. La palabra "variante" se reserva para las tres entradas (research.md D8)
- [X] T018 [US1] Fase 5.c en `code/act4/act4.ipynb`: elegir el modelo final con `METRICA_PRINCIPAL` (fijada en T007) y ajustar una rejilla pequeña (≤ 3 valores por hiperparámetro) con `GridSearchCV` usando `METRICA_PRINCIPAL` como `scoring` sobre entrenamiento (FR-020)
- [X] T019 [US1] Fase 6.a en `code/act4/act4.ipynb`: evaluar el modelo final en prueba una sola vez: informe de métricas, matriz de confusión y curva ROC con AUC (FR-022)

**Checkpoint**: el flujo técnico completo se ejecuta y produce un modelo final evaluado

---

## Phase 4: User Story 2 - Cada decisión justificada con los datos (Priority: P1)

**Goal**: cada fase explica qué se decidió y por qué, con fórmulas y lectura de símbolos

**Independent Test**: para las 9 decisiones de SC-004 se localiza su párrafo `**Decisión:** … **Justificación:**` y la salida que cita; cada método y métrica de research.md D9 tiene fórmula y tabla de símbolos (quickstart.md §2, §4)

- [X] T020 [US2] Escribir en `code/act4/act4.ipynb` las celdas de fórmula `$$ … $$` con tabla `Símbolo | Lectura | Significado` para los 19 métodos y métricas de research.md D9, cada una junto a su primer uso (estandarización en 3.a.i, Pearson en 2.c, IQR en 3.a.ii, PCA en 4.a, validación cruzada k-fold en 4.c (su primer uso), modelos en 5.a y métricas en 6.a, cada uno con una frase y un enlace desde 4.c, donde se usan por primera vez), con los nombres canónicos de `GLOSSARY.md` (FR-025)
- [X] T021 [US2] Conclusiones de las fases 1 y 2 en `code/act4/act4.ipynb`: estado de los datos; balance de clases (proporciones y la referencia trivial ≈ 80 % de tasa de aciertos) y qué condiciona; redundancias encontradas; variables que separan y que no (FR-003, FR-007, FR-008, FR-009)
- [X] T022 [US2] Conclusión de la fase 3 en `code/act4/act4.ipynb`: escalado por tipo de modelo, valores atípicos (error de medida frente a información real), variables seleccionadas (indicando que la selección se hizo sólo con entrenamiento) y clase positiva, cada una con la salida que la sostiene (FR-010–FR-013)
- [X] T023 [US2] Fase 5.a en `code/act4/act4.ipynb`: análisis de qué modelos del curso son adecuados según el comportamiento de los datos (separabilidad vista en 2.b, redundancia, desbalance, interpretabilidad) y conclusión de la fase 5 justificando que la complejidad del modelo final la piden los datos, con la diferencia entrenamiento − validación como evidencia de sobreajuste o infraajuste (FR-017, FR-020)
- [X] T024 [US2] Fase 6.a en `code/act4/act4.ipynb`: desarrollar la justificación de `METRICA_PRINCIPAL` (elegida en T007) con el criterio de research.md D2 (coste de falsos negativos y falsos positivos de `spiral`), justificarla frente a sensibilidad, especificidad, precisión, F1 Score, macro F1 Score y AUC, explicar por qué la tasa de aciertos sola no basta, e interpretar la matriz de confusión de prueba (qué clase se confunde más); cerrar la fase 6 con una celda que empiece por `**Decisión:**` y contenga `**Justificación:**`, citando la matriz de confusión de prueba (FR-003, FR-021, FR-022)

**Checkpoint**: un lector que sólo lee el markdown reconstruye qué se hizo y por qué (SC-007)

---

## Phase 5: User Story 3 - PCA analizado, no sólo aplicado (Priority: P2)

**Goal**: comparación justa con y sin PCA y explicación de qué resuelve PCA aquí

**Independent Test**: la tabla comparativa tiene cada modelo en las 3 variantes, mismas métricas y misma partición; la vista de variantes muestra `Δ selección` y `Δ PCA` por modelo, y un párrafo interpreta ambas diferencias (quickstart.md §2)

- [X] T025 [US3] Fase 4.c en `code/act4/act4.ipynb`: a partir de la tabla de T015, mostrar la vista de variantes de contracts/notebook-structure.md: tabla pivotada (una fila por modelo, una columna por variante con `METRICA_PRINCIPAL` como media ± desviación, más `Δ selección` = seleccionadas sin PCA − 13 sin PCA y `Δ PCA` = con PCA − 13 sin PCA) y un gráfico de barras agrupadas por modelo con la desviación como barra de error (FR-016, research.md D7)
- [X] T026 [US3] Fase 4.c en `code/act4/act4.ipynb`: mostrar las cargas (loadings) de los primeros componentes para ver qué variables combina cada uno, como evidencia de la pérdida de interpretabilidad (FR-016)
- [X] T027 [US3] Conclusión de la fase 4 en `code/act4/act4.ipynb`: qué problema resuelve PCA aquí (rango 9 de 13, magnitudes con r ≈ 0,99), qué se gana y qué se pierde en rendimiento e interpretabilidad, y por qué afecta distinto a modelos lineales y a árboles, distinguiendo el efecto de la selección de variables (`Δ selección`) del efecto de PCA (`Δ PCA`) con las cifras de la vista de variantes, y tratando como empate toda diferencia menor que la desviación entre pliegues (FR-016, research.md D7)

**Checkpoint**: PCA se puede defender sin mirar el resto del notebook

---

## Phase 6: User Story 4 - Reflexión final honesta (Priority: P3)

**Goal**: cierre que responde a 7.a, 7.b y 7.c con cifras del notebook

**Independent Test**: la sección 7 responde las tres preguntas y cada cifra coincide con una salida (SC-006)

- [X] T028 [US4] Fase 7.a en `code/act4/act4.ipynb`: tabla comparativa final ordenada por la métrica principal (todos los modelos × las 3 variantes, más la referencia trivial), seguida de la vista de variantes de 4.c recalculada con los modelos de T017 (si los hay); el modelo final ajustado con la rejilla se muestra como fila aparte "Modelo final (rejilla)", fuera de la vista de variantes, y comentario breve (FR-023)
- [X] T029 [US4] Fases 7.b y 7.c en `code/act4/act4.ipynb`: si el modelo elegido fue apropiado, papel de PCA e interpretabilidad, y si convendría ajustar parámetros u otro enfoque (p. ej. regularización L1, ajuste del umbral de decisión); conclusión de la fase 7 con `**Decisión:**` y `**Justificación:**` (FR-023)

**Checkpoint**: todas las historias completas

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: ejecución limpia y validación contra quickstart.md

- [X] T030 Ejecutar `code/act4/act4.ipynb` desde kernel limpio con `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600` desde `code/act4/` y guardar con salidas (SC-001, quickstart.md §1)
- [X] T031 Comprobar la estructura de `code/act4/act4.ipynb` con un script nbformat en el directorio scratchpad: 7 encabezados de fase y 17 de subapartado en orden, conclusión por fase, 0 salidas de error, ≥ 19 bloques `$$` con tabla de símbolos, tabla comparativa con referencia y ≥ 4 modelos × 3 variantes con las etiquetas exactas del contrato, y vista de variantes con columnas `Δ selección` y `Δ PCA` (SC-002, SC-003, SC-005, SC-008, quickstart.md §2)
- [X] T032 Revisar el vocabulario de las celdas markdown de `code/act4/act4.ipynb` contra los `_Evitar_` de `GLOSSARY.md` (quickstart.md §3) y corregir lo que aparezca (FR-001)
- [X] T033 Contrastar cada cifra citada en el markdown de `code/act4/act4.ipynb` con su salida tras la ejecución final y corregir discrepancias; si se corrige algo, repetir T030 (SC-006, FR-024)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: sin dependencias; T001 y T002 en paralelo
- **Foundational (Phase 2)**: depende de T001 (imports) — bloquea todas las historias
- **US1 (Phase 3)**: depende de la fase 2; T005 → T019 en orden (cada fase usa las variables de la anterior)
- **US2 (Phase 4)**: depende de US1 (las justificaciones citan sus salidas) y de T002 (nombres canónicos en T020)
- **US3 (Phase 5)**: depende de T014 y T015 (PCA y tabla comparativa en 3 variantes); puede ir en paralelo con US2 si se coordina la edición del notebook
- **US4 (Phase 6)**: depende de US1 y US3 (la tabla final incluye las variantes con PCA)
- **Polish (Phase 7)**: depende de todo lo anterior

### Parallel Opportunities

- T001 y T002 tocan ficheros distintos (`.venv`, `GLOSSARY.md`).
- El resto edita `code/act4/act4.ipynb`: no se marca [P]. Si se divide el trabajo, US2 (celdas markdown de fases 1–3, 5–6) y US3 (celdas de la fase 4) tocan celdas distintas y pueden escribirse en paralelo y fusionarse antes de T030.

## Parallel Example: Setup

```bash
Task: "Instalar seaborn en .venv (T001)"
Task: "Añadir términos de PCA, escalado, valor atípico y random forest a GLOSSARY.md vía domain-modeling (T002)"
```

## Implementation Strategy

### MVP First (User Story 1)

1. Fases 1 y 2 → esqueleto ejecutable.
2. US1 → flujo técnico completo con salidas.
3. **Validar**: ejecución limpia (quickstart.md §1). Ya es una entrega mínima, pero sin justificaciones no cumple el criterio de evaluación del profesor.

### Incremental Delivery

1. US1 → flujo ejecutable.
2. US2 → justificaciones y fórmulas (imprescindible para la nota).
3. US3 → análisis de PCA.
4. US4 → conclusión.
5. Polish → ejecución final y comprobaciones.

## Notes

- Las decisiones dependientes de los datos (métrica principal, variables, atípicos, `K_PCA`, `class_weight`, modelo final) las toma el notebook con el criterio de research.md; si una salida contradice lo previsto en research.md, manda la salida y se justifica.
- No modificar nada en `code/act4/assets/`.
