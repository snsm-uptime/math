# Tasks: Resumen segmentado de probabilidad y estadística para IA

**Input**: Design documents from `/specs/001-probabilidad-estadistica-resumen/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: No se pidieron pruebas automatizadas. La validación es la de `quickstart.md` (lectura, cifras, terminología) y las preguntas de validación dentro de cada segmento.

**Organization**: Tareas agrupadas por historia de usuario. Cada segmento es un archivo, así que las historias pueden escribirse en paralelo una vez completada la fase fundacional.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Puede correr en paralelo (archivos distintos, sin dependencias pendientes)
- **[Story]**: Historia de usuario a la que pertenece (US1 a US5)
- Rutas exactas en cada descripción. Raíz del vault: `probabilidad-estadistica/`

**Citas de modelo**: los campos restringidos se citan como `data-model.md: Entidad.campo` en la tarea que los implementa. Las restricciones no se copian aquí.

---

## Phase 1: Setup (Infraestructura compartida)

**Purpose**: Crear la carpeta donde vive el resumen

- [X] T001 Crear la carpeta `probabilidad-estadistica/resumen/` (vacía por ahora, según plan.md: Source Code)

---

## Phase 2: Foundational (Prerrequisitos bloqueantes)

**Purpose**: Glosario y notación compartidos por todas las historias. Ninguna historia debe empezar antes de cerrar esta fase.

- [x] T002 Añadir las entradas "Macro F1 Score" y "Micro F1 Score" a `GLOSSARY.md` mediante `/harness:domain-modeling` (hecho en la sesión de clarificación; Micro F1 corregido a Tasa de aciertos en multiclase)
- [X] T003 [P] Crear `probabilidad-estadistica/resumen/00-leeme.md` con orden de lectura, convenciones de notación y enlaces a los segmentos `01` a `08` (FR-001)
- [X] T004 [P] Crear `probabilidad-estadistica/resumen/06-glosario-notacion.md` con cada símbolo de las fórmulas (E[X], Var(X), P(A|B), VP, FP, FN, VN, λ, μ, σ, H₀, Hₐ, Fβ) y su nombre en español (FR-004; data-model.md: Concepto.simbolo, Fórmula.simbolos)
- [X] T005 [P] Crear `probabilidad-estadistica/resumen/07-discrepancias.md` con las cuatro discrepancias del apunte: doble significado de "precisión", etiqueta de especificidad como *False Negative Rate*, regla de la suma general y varianza de la aseguradora (solución escrita 98 019 900 €², cálculo correcto 99 000 000 €²) (FR-008; ver `GLOSSARY.md` notas de Regla de la suma y Especificidad)

**Checkpoint**: Glosario y notación listos. Las historias pueden comenzar en paralelo.

---

## Phase 3: User Story 1 - Fundamentos: incertidumbre, esperanza, varianza y covarianza (Priority: P1) 🎯 MVP

**Goal**: Un lector sin experiencia entiende esperanza, varianza, desviación estándar y covarianza, y elige cuándo usar cada una.

**Independent Test**: El lector calcula E[X] = 3.5 para un dado justo y clasifica una covarianza positiva (spec.md, US1).

### Implementation for User Story 1

- [X] T006 [P] [US1] Escribir el cuerpo de `probabilidad-estadistica/resumen/01-fundamentos.md`: definición, fórmula leída en palabras, ejemplo del dado (E[X] = 3.5), varianza, desviación estándar y covarianza, cada uno con caso de uso y caso de no uso (FR-002, FR-003; data-model.md: Segmento.titulo, Segmento.prioridad, Segmento.casos_de_uso, Fórmula.simbolos, Ejemplo.resultado)
- [X] T007 [US1] Añadir al final de `probabilidad-estadistica/resumen/01-fundamentos.md` al menos dos preguntas de validación con respuesta y explicación, cubriendo cálculo (E[X] del dado) y elección (varianza vs. covarianza) (FR-006, FR-007; data-model.md: Segmento.preguntas, Pregunta de validación.nivel, Pregunta de validación.respuesta)

**Checkpoint**: US1 se lee y valida solo. Es el MVP.

---

## Phase 4: User Story 2 - Reglas de probabilidad y Teorema de Bayes (Priority: P1)

**Goal**: El lector aplica la regla del producto, la regla de la suma y Bayes, y nombra a priori, a posteriori y marginal.

**Independent Test**: Con P(Cáncer) = 0.10, P(Fumador) = 0.30 y P(Fumador | Cáncer) = 0.50, el lector obtiene P(Cáncer | Fumador) ≈ 0.167 (spec.md, US2).

### Implementation for User Story 2

- [X] T008 [P] [US2] Escribir el cuerpo de `probabilidad-estadistica/resumen/02-reglas-y-bayes.md`: regla del producto, regla de la suma con la fórmula general (P(A ∪ B) = P(A) + P(B) − P(A ∩ B), con su caso excluyente), y Teorema de Bayes con los términos a priori, a posteriori y marginal (FR-002, FR-003, FR-005; data-model.md: Segmento.titulo, Segmento.prioridad, Segmento.casos_de_uso, Fórmula.simbolos, Ejemplo.resultado)
- [X] T009 [US2] Añadir a `probabilidad-estadistica/resumen/02-reglas-y-bayes.md` las preguntas de validación, incluyendo el cálculo de Bayes (0.167) y la regla de la suma con eventos excluyentes; incluir la nota del caso P(B) = 0 de la spec (data-model.md: Segmento.preguntas, Pregunta de validación.nivel, Pregunta de validación.respuesta) (FR-006, FR-007)

**Checkpoint**: US2 se valida sin US1 excepto por los conceptos de esperanza que aparecen en ejemplos.

---

## Phase 5: User Story 3 - Métricas de evaluación para clasificadores (Priority: P2)

**Goal**: El lector lee la matriz de confusión y elige precisión, sensibilidad, especificidad, valores predictivos, F1 o Fβ según el costo del error.

**Independent Test**: Con VP = 40, FP = 10, FN = 5, VN = 45, el lector obtiene tasa de aciertos 0.85 (precisión 0.80) y justifica sensibilidad o Fβ con β > 1 en detección de enfermedad (spec.md, US3).

**Dependencias**: T002 (glosario de Macro F1 y Micro F1) debe estar cerrado antes de escribir el segmento.

### Implementation for User Story 3

- [X] T010 [P] [US3] Escribir el cuerpo de `probabilidad-estadistica/resumen/03-metricas-clasificacion.md`: matriz de confusión, precisión VP / (VP + FP), Tasa de aciertos (VP + VN) / total con su advertencia de clases balanceadas, sensibilidad, especificidad con la fórmula VN / (VN + FP), valores predictivos, F1 y Fβ, y Macro F1 vs. Micro F1 con el caso 4×4 (FR-002, FR-003, FR-005; data-model.md: Segmento.titulo, Segmento.casos_de_uso, Fórmula.simbolos, Ejemplo.resultado)
- [X] T011 [US3] Añadir a `probabilidad-estadistica/resumen/03-metricas-clasificacion.md` las preguntas de validación: precisión (0.80) y tasa de aciertos (0.85) con los datos de ejemplo y elección de métrica en detección de enfermedad (data-model.md: Segmento.preguntas, Pregunta de validación.nivel, Pregunta de validación.respuesta) (FR-006, FR-007)

**Checkpoint**: US3 se valida con sus propias cifras.

---

## Phase 6: User Story 4 - Distribuciones de probabilidad (Priority: P2)

**Goal**: El lector identifica la distribución de un fenómeno, lee su función y calcula un caso con Python.

**Independent Test**: Dado "4 de 10 defectuosos con p = 0.1", "λ = 5 llamadas por minuto" y "uniforme entre 5 y 15 minutos", el lector elige la distribución correcta y calcula la probabilidad o el valor esperado (spec.md, US4).

### Implementation for User Story 4

- [X] T012 [P] [US4] Escribir el cuerpo de `probabilidad-estadistica/resumen/04-distribuciones.md`: binomial, normal (regla empírica 68% entre 160 y 180 cm), Poisson (E[X] = λ = Var[X]), uniforme continua y discreta, y exponencial (media 1/λ = 10 minutos), cada una con caso de uso y caso de no uso (FR-002, FR-003; data-model.md: Segmento.titulo, Segmento.casos_de_uso, Fórmula.simbolos, Ejemplo.resultado)
- [X] T013 [US4] Añadir a `probabilidad-estadistica/resumen/04-distribuciones.md` una sección de Python por distribución tomada del apunte, con explicación de cada línea clave y sin ejecutar el código como parte de la spec (FR-009; spec.md Assumptions). Fuente: `probabilidad-estadistica/assets/apuntes-probabilidad-y-estadistica.pdf` y el notebook de `probabilidad-estadistica/assets/solved-notebook/`
- [X] T014 [US4] Añadir a `probabilidad-estadistica/resumen/04-distribuciones.md` al menos dos preguntas de validación: elegir Poisson en lugar de binomial, y calcular el valor esperado del tiempo entre llamadas (data-model.md: Segmento.preguntas, Pregunta de validación.nivel, Pregunta de validación.respuesta) (FR-006, FR-007)

**Checkpoint**: US4 se valida sin depender de US5.

---

## Phase 7: User Story 5 - Medidas de información e inferencia estadística (Priority: P3)

**Goal**: El lector usa entropía, entropía cruzada, Z-score y una prueba de hipótesis para decidir si la diferencia en un A/B test es significativa.

**Independent Test**: Con los datos del A/B test (1000 visitantes por diseño; 150 y 180 clics), el lector obtiene t ≈ −1.81 y valor P ≈ 0.07, y no rechaza H₀ con umbral 0.05 (spec.md, US5; clarificación de la sesión 2026-11-26).

### Implementation for User Story 5

- [X] T015 [P] [US5] Escribir el cuerpo de `probabilidad-estadistica/resumen/05-informacion-inferencia.md`: entropía (máxima de 2 bits en 4 resultados uniformes; caso de una sola opción = 0), entropía cruzada y su relación con el entrenamiento, Z-score (z = (x − μ) / σ, con x = 85, μ = 75, σ = 5 → 2), y las definiciones de H₀ y Hₐ (FR-002, FR-003; data-model.md: Segmento.titulo, Segmento.casos_de_uso, Fórmula.simbolos, Ejemplo.resultado)
- [X] T016 [US5] Añadir a `probabilidad-estadistica/resumen/05-informacion-inferencia.md` el ejemplo A/B con la fórmula agrupada del apunte: t = (p_A − p_B) / sqrt(p(1−p)(1/n_A + 1/n_B)), t ≈ −1.81, df = min(n) − 1 = 999, valor P bilateral ≈ 0.07, y la decisión de no rechazar H₀ con umbral 0.05. Anotar que la etiqueta "estadística t" es un nombre impreciso (ver spec.md, Clarifications) (data-model.md: Ejemplo.resultado, Ejemplo.origen)
- [X] T017 [US5] Añadir a `probabilidad-estadistica/resumen/05-informacion-inferencia.md` al menos dos preguntas de validación: calcular la entropía de una distribución uniforme y ejecutar el A/B test con la regla de decisión declarada antes del experimento (data-model.md: Segmento.preguntas, Pregunta de validación.nivel, Pregunta de validación.respuesta) (FR-006, FR-007)

**Checkpoint**: Las cinco historias están completas en sus segmentos.

---

## Phase 8: User Story 6 - Ajuste a una distribución (Priority: P3)

**Goal**: El lector valida si una muestra sigue una distribución teórica, con Q-Q plot y tests de bondad de ajuste.

**Independent Test**: Con las alturas de `heights_data.csv` y un Q-Q plot frente a la normal, el lector decide la compatibilidad y justifica el método (spec.md, US6).

### Implementation for User Story 6

- [X] T023 [P] [US6] Escribir el cuerpo de `probabilidad-estadistica/resumen/05b-ajuste-a-distribucion.md`: H₀: X ~ F frente a H₁, valor P, Kolmogorov-Smirnov, Anderson-Darling, Shapiro-Wilk y construcción del Q-Q plot, con caso de uso y caso de no uso (FR-011; data-model.md: Segmento.titulo, Segmento.prioridad, Segmento.casos_de_uso, Fórmula.simbolos). Fuente: celdas 66 a 67 del notebook `probabilidad-estadistica/assets/solved-notebook/310-s-Probabilidad-y-Estadistica-en-IA.ipynb`
- [X] T024 [US6] Añadir a `probabilidad-estadistica/resumen/05b-ajuste-a-distribucion.md` el código del Q-Q plot tomado de la celda 67 del notebook (`heights_data.csv`, columna "Height (cm)", `stats.probplot`) con explicación de cada línea clave (FR-009, FR-011)
- [X] T025 [US6] Añadir a `probabilidad-estadistica/resumen/05b-ajuste-a-distribucion.md` al menos dos preguntas de validación: plantear H₀ y H₁ para una muestra, y elegir Anderson-Darling frente a Shapiro-Wilk para colas pesadas (data-model.md: Segmento.preguntas, Pregunta de validación.nivel, Pregunta de validación.respuesta) (FR-006, FR-007)

**Checkpoint**: US6 se valida sin depender de otras historias.

---

## Phase N: Polish & Comprobación transversal

**Purpose**: Comprobación final mixta, enlaces y verificación

- [X] T026 Crear `probabilidad-estadistica/resumen/08-comprobacion-final.md` con preguntas mixtas de los seis segmentos y sus respuestas con explicación (FR-010; data-model.md: Segmento.preguntas, Pregunta de validación.respuesta). Depende de T007, T009, T011, T014, T017, T025
- [X] T027 [P] Enlazar el resumen desde `probabilidad-estadistica/index.md` apuntando a `probabilidad-estadistica/resumen/00-leeme.md`
- [X] T028 [P] Revisar todos los archivos de `probabilidad-estadistica/resumen/` contra los términos de `_Evitar_` de `GLOSSARY.md` (quickstart.md, Paso 3; SC-004)
- [X] T029 [P] Verificar las cifras de la tabla de `specs/001-probabilidad-estadistica-resumen/quickstart.md` (Paso 2) contra el resumen, con un script temporal en el scratchpad que no se commitea
- [ ] T030 Ejecutar la validación completa de `specs/001-probabilidad-estadistica-resumen/quickstart.md` (Pasos 1 a 5) y registrar el resultado de cada paso

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: sin dependencias
- **Foundational (Phase 2)**: depende de Setup; bloquea todas las historias
- **User Stories (Phases 3 a 8)**: dependen de Foundational. US1 y US2 son P1; US3 y US4 son P2; US5 y US6 son P3. Cada historia escribe su propio archivo
- **Polish (Phase N)**: depende de todas las historias

### User Story Dependencies

- **US1 (P1)**: sin dependencias de otras historias
- **US2 (P1)**: sin dependencias de otras historias
- **US3 (P2)**: requiere T002 cerrada (glosario de Macro F1 y Micro F1). Conceptualmente se apoya en probabilidad condicional de US2, pero se puede escribir antes
- **US4 (P2)**: sin dependencias de otras historias
- **US5 (P3)**: sin dependencias de otras historias

### Within Each User Story

- El cuerpo del segmento (T006, T008, T010, T012, T015) va antes de sus preguntas de validación (T007, T009, T011, T014, T017), porque ambas tareas tocan el mismo archivo
- Para US4, T013 también escribe en `04-distribuciones.md`, así que no es paralela a T012

### Parallel Opportunities

- Fase 2: T003, T004 y T005 en paralelo (archivos distintos), después de T002 o en paralelo con ella
- Cuerpos de historias: T006, T008, T010, T012 y T015 en paralelo una vez cerrada la Fase 2 (archivos distintos)
- Polish: T027, T028 y T029 en paralelo; T026 y T030 al final

---

## Parallel Example: Fase 2 y cuerpos de historias

```bash
# Fase 2 (después de T001):
Task: "Crear 00-leeme.md en probabilidad-estadistica/resumen/00-leeme.md"
Task: "Crear 06-glosario-notacion.md en probabilidad-estadistica/resumen/06-glosario-notacion.md"
Task: "Crear 07-discrepancias.md en probabilidad-estadistica/resumen/07-discrepancias.md"

# Cuerpos de historias (después de Fase 2):
Task: "US1 cuerpo en probabilidad-estadistica/resumen/01-fundamentos.md"
Task: "US2 cuerpo en probabilidad-estadistica/resumen/02-reglas-y-bayes.md"
Task: "US3 cuerpo en probabilidad-estadistica/resumen/03-metricas-clasificacion.md"
Task: "US4 cuerpo en probabilidad-estadistica/resumen/04-distribuciones.md"
Task: "US5 cuerpo en probabilidad-estadistica/resumen/05-informacion-inferencia.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Completar Phase 1: Setup (T001)
2. Completar Phase 2: Foundational (T002 a T005)
3. Completar Phase 3: US1 (T006, T007)
4. **STOP y VALIDAR**: un lector resuelve el segmento 01 sin consultar el apunte
5. Continuar con US2 y el resto

### Incremental Delivery

1. Setup + Foundational → glosario y notación listos
2. US1 → MVP validado
3. US2, US3, US4, US5 → cada segmento validado por separado
4. Polish → comprobación final y enlaces

---

## Notes

- Ninguna tarea edita `GLOSSARY.md` directamente; T002 usa `/harness:domain-modeling`
- Las cifras de ejemplo deben coincidir con la tabla de `quickstart.md`
- Ningún término de `_Evitar_` aparece en el resumen; las formas canónicas son Precisión, Sensibilidad, Distribución normal, Evento, Valor P
- El código Python del apunte es referencia; no se ejecuta como parte de la spec
