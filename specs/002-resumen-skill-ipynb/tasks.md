# Tasks: Skill de resumen en notebooks para probabilidad y estadística

**Input**: Design documents from `/specs/002-resumen-skill-ipynb/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/skill-interface.md, quickstart.md

**Tests**: La spec no pide TDD. El plan sí pide una prueba de humo (`tests/resumen-ipynb.sh`), que va en la fase final.

**Organization**: Las tareas se agrupan por historia de usuario para implementar y probar cada una por separado.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Puede correr en paralelo (archivos distintos, sin dependencias pendientes)
- **[Story]**: Historia de usuario a la que pertenece (US1 a US5)
- Cada tarea incluye la ruta exacta del archivo

## Path Conventions

Skill en `skills/resumen-ipynb/`; notebooks de salida en `3-probabilidad-estadistica/resumen/<tema>/`; pruebas en `tests/`.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Estructura de carpetas y verificación del entorno

- [X] T001 Crear la estructura `skills/resumen-ipynb/scripts/cells/` según la sección Source Code de specs/002-resumen-skill-ipynb/plan.md
- [X] T002 Verificar que `.venv` importa pandas, numpy, scipy, nbformat, nbconvert e ipykernel, como indica la sección Technical Context de specs/002-resumen-skill-ipynb/plan.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Infraestructura que todas las historias necesitan. Debe completarse antes de cualquier historia.

**⚠️ CRITICAL**: Ninguna historia puede empezar hasta terminar esta fase.

- [X] T003 Implementar el lector de `GLOSSARY.md` en skills/resumen-ipynb/scripts/glosario.py: extrae nombre canónico, definición, lista `_Evitar_` y notas, según la entidad Término canónico de specs/002-resumen-skill-ipynb/data-model.md
- [X] T004 Implementar la resolución del tema en skills/resumen-ipynb/scripts/build_notebook.py: si `<tema>` no existe, lista los temas de `3-probabilidad-estadistica/resumen/` y sale sin crear archivos (contrato de errores en specs/002-resumen-skill-ipynb/contracts/skill-interface.md)
- [X] T005 Implementar el guard de sobrescritura en skills/resumen-ipynb/scripts/build_notebook.py: si el `.ipynb` ya existe, sale con código distinto de cero salvo que se pase `--overwrite` (FR-015 de specs/002-resumen-skill-ipynb/spec.md)
- [X] T006 Implementar el escritor nbformat 4 y el orden de celdas en skills/resumen-ipynb/scripts/build_notebook.py: llama a los constructores de `scripts/cells/` en el orden del contrato, y acepta `--salida-dir` para pruebas (plan.md, decisión 1 de specs/002-resumen-skill-ipynb/research.md)
- [X] T007 [P] Implementar skills/resumen-ipynb/scripts/execute_check.sh: ejecuta el notebook con `nbconvert --execute` usando el kernel `python3` de `.venv` y termina con error si alguna celda falla (FR-008)
- [X] T008 [P] Escribir la plantilla de skills/resumen-ipynb/SKILL.md: frontmatter con descripción, invocación sólo por comando (FR-016), y el flujo resolver tema → leer glosario → construir → ejecutar → reportar

**Checkpoint**: Infraestructura lista. Las historias pueden empezar.

---

## Phase 3: User Story 1 - Resumen ejecutable de un tema (Priority: P1) 🎯 MVP

**Goal**: El notebook explica el concepto, muestra la fórmula con su nombre y enlaza el mapa de conocimientos.

**Independent Test**: Invocar la skill con un tema y comprobar que el notebook tiene las secciones de definición, mapa de conocimientos y teoría, y que ejecuta sin errores (con `execute_check.sh`).

- [X] T009 [P] [US1] Implementar skills/resumen-ipynb/scripts/cells/teoria.py: celdas de título y definición, Mapa de conocimientos con enlaces relativos a los Markdown del tema, y Teoría con fórmulas en `$$ ... $$` precedidas por su nombre (celdas 1, 2, 4 y 7 del contrato)
- [X] T010 [US1] Registrar el constructor `teoria` en el orden de celdas de skills/resumen-ipynb/scripts/build_notebook.py (depende de T006 y T009)

**Checkpoint**: US1 funciona por sí sola.

---

## Phase 4: User Story 2 - Lectura de fórmulas y nombres de variables (Priority: P1)

**Goal**: Cada fórmula tiene una tabla de símbolos con nombre canónico, lectura, significado y equivalente en Python.

**Independent Test**: Para la fórmula de Bayes, la tabla lista P(A), P(B|A) y P(B) con sus nombres canónicos de GLOSSARY.md (Probabilidad a priori, Probabilidad marginal, etc.).

- [X] T011 [P] [US2] Implementar skills/resumen-ipynb/scripts/cells/lectura.py: tabla `Símbolo | Lectura | Significado | Python` por fórmula, con nombres tomados de skills/resumen-ipynb/scripts/glosario.py (celda 5 del contrato; FR-005 y data-model.md, entidad Fórmula leída)
- [X] T012 [US2] Registrar el constructor `lectura` en el orden de celdas de skills/resumen-ipynb/scripts/build_notebook.py (depende de T006 y T011)

**Checkpoint**: US1 y US2 funcionan.

---

## Phase 5: User Story 3 - Cálculo reproducible con pandas (Priority: P2)

**Goal**: Los ejemplos usan pandas y comparan contra los valores de referencia con una diferencia relativa de hasta 1%.

**Independent Test**: Con la matriz VP=40, FP=10, FN=5, VN=45, el notebook calcula precisión 0.80 y tasa de aciertos 0.85 con un DataFrame, y falla si el valor cambia.

- [X] T013 [P] [US3] Implementar skills/resumen-ipynb/scripts/cells/pandas_ejemplo.py: celdas de datos en DataFrame o Series, pasos con `assert` y comparación con `np.isclose(calculado, referencia, rtol=0.01)` (FR-002, FR-007; celda 6 del contrato)
- [X] T014 [US3] Registrar el constructor `pandas_ejemplo` en el orden de celdas de skills/resumen-ipynb/scripts/build_notebook.py (depende de T006 y T013)

**Checkpoint**: US1 a US3 funcionan.

---

## Phase 6: User Story 4 - Integración con /qna-ipynb para practicar (Priority: P2)

**Goal**: Al final hay preguntas de validación y la resolución completa se delega a `/qna-ipynb`.

**Independent Test**: El notebook termina con al menos una pregunta de validación, con su respuesta en una celda aparte, y la skill delega la resolución a `/qna-ipynb` cuando el lector la pide.

- [X] T015 [P] [US4] Implementar skills/resumen-ipynb/scripts/cells/validacion.py: al menos una pregunta de validación con respuesta en celda aparte, y la oferta de resolverla con `/qna-ipynb` (FR-009; celda 8 del contrato)
- [X] T016 [US4] Registrar el constructor `validacion` en el orden de celdas de skills/resumen-ipynb/scripts/build_notebook.py (depende de T006 y T015)
- [X] T017 [US4] Documentar en skills/resumen-ipynb/SKILL.md la delegación a `/qna-ipynb` sin reimplementar su lógica (FR-010; ver el riesgo de rutas en specs/002-resumen-skill-ipynb/research.md, decisión 5)

**Checkpoint**: US1 a US4 funcionan.

---

## Phase 7: User Story 5 - Terminología coherente con el glosario (Priority: P3)

**Goal**: Los términos vienen de `GLOSSARY.md`, las discrepancias del apunte se anotan y los términos sin definir se marcan como pendientes.

**Independent Test**: Un tema con un concepto fuera del glosario produce la marca "término pendiente de glosario", y ningún término de `_Evitar_` aparece fuera de una nota.

- [X] T018 [P] [US5] Implementar skills/resumen-ipynb/scripts/cells/glosario.py: tabla de términos canónicos del tema, nota por cada discrepancia del apunte (FR-011) y marca "término pendiente de glosario" para los términos no definidos (FR-012)
- [X] T019 [US5] Registrar el constructor `glosario` en el orden de celdas de skills/resumen-ipynb/scripts/build_notebook.py (depende de T006 y T018)
- [X] T020 [US5] Documentar en skills/resumen-ipynb/SKILL.md las reglas de terminología: no editar `GLOSSARY.md` ni `GLOSSARY-MAP.md` (FR-013) y no escribir en `specs/` ni `.specify/` (FR-014)

**Checkpoint**: Las cinco historias funcionan.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Prueba de humo, validación contra quickstart y revisión final

- [X] T021 Escribir tests/resumen-ipynb.sh: genera el notebook de `02-reglas-y-bayes` en un directorio temporal con `--salida-dir`, lo ejecuta con `execute_check.sh` y falla si aparece un término de `_Evitar_` fuera de una nota (SC-001, SC-003)
- [X] T022 Ejecutar `tests/run.sh` y corregir fallos de specs/002-resumen-skill-ipynb/quickstart.md, pasos 2 a 4 (depende de T021)
- [X] T023 [P] Comprobar el guard de sobrescritura con el paso 5 de specs/002-resumen-skill-ipynb/quickstart.md sobre `3-probabilidad-estadistica/resumen/02-reglas-y-bayes/bayes.ipynb`, sin pasar `--overwrite`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: sin dependencias.
- **Foundational (Phase 2)**: depende de Setup; bloquea todas las historias.
- **User Stories (Phases 3-7)**: dependen de Foundational. El orden de prioridad es US1 y US2 (P1), US3 y US4 (P2), US5 (P3).
- **Polish (Phase 8)**: depende de las historias que se quieran incluir.

### Story Dependencies

- **US1 (P1)**: sólo Foundational. Es el MVP.
- **US2 (P1)**: sólo Foundational; usa `glosario.py` (T003).
- **US3 (P2)**: sólo Foundational.
- **US4 (P2)**: sólo Foundational; depende de que existan las celdas de las demás historias para tener algo que validar en la prueba.
- **US5 (P3)**: sólo Foundational; las reglas de terminología se aplican a todo el texto.

### Within Each Story

- El archivo de celdas (`scripts/cells/*.py`) va antes que su registro en `build_notebook.py`.
- Los registros de `build_notebook.py` se hacen en serie porque tocan el mismo archivo.

### Parallel Opportunities

- Setup: T001 y T002 pueden ir juntos.
- Foundational: T007 y T008 son [P]; T003 es independiente de T004 a T006.
- Historias: los archivos `scripts/cells/*.py` (T009, T011, T013, T015, T018) son [P] entre sí.

---

## Parallel Example: User Story 2

```bash
# En paralelo, si hay varias personas:
Task: "T011 Implementar skills/resumen-ipynb/scripts/cells/lectura.py"
# Después, en serie:
Task: "T012 Registrar el constructor lectura en skills/resumen-ipynb/scripts/build_notebook.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 only)

1. Completar Setup (T001-T002).
2. Completar Foundational (T003-T008), que es crítica.
3. Completar US1 (T009-T010).
4. Parar y validar: generar un notebook y ejecutarlo con `execute_check.sh`.

### Incremental Delivery

1. Setup + Foundational → infraestructura lista.
2. Agregar US1 → MVP.
3. Agregar US2, luego US3 → fórmulas leídas y cálculos con pandas.
4. Agregar US4, luego US5 → práctica y terminología.
5. Polish → prueba de humo y validación contra quickstart.

---

## Notes

- Total de tareas: 23 (Setup 2, Foundational 6, US1 2, US2 2, US3 2, US4 3, US5 3, Polish 3).
- La entidad Fórmula leída (data-model.md) no tiene campos con límites numéricos; sus reglas son la correspondencia con `GLOSSARY.md` (FR-012) y la cobertura de símbolos (FR-005).
- Ninguna tarea edita `GLOSSARY.md`, `GLOSSARY-MAP.md`, `specs/` ni `.specify/` (FR-013, FR-014).
