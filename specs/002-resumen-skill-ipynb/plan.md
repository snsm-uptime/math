# Implementation Plan: Skill de resumen en notebooks para probabilidad y estadística

**Branch**: `002-resumen-skill-ipynb` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/002-resumen-skill-ipynb/spec.md`

## Summary

Una skill de plugin (`harness:resumen-ipynb`) que, al invocarla el usuario con su comando de barra y un tema, genera un notebook `.ipynb` junto al resumen Markdown del tema (`3-probabilidad-estadistica/resumen/<tema>/`). El notebook explica el concepto, lee cada símbolo con su nombre canónico de `GLOSSARY.md`, calcula los ejemplos con Python, pandas y NumPy, compara contra los valores de referencia con una diferencia relativa de hasta 1%, y ofrece preguntas de validación que delega a `/qna-ipynb`. Antes de sobrescribir un notebook existente, pregunta al lector. El enfoque técnico es generar las celdas desde un script que usa `nbformat` y comprobar la ejecución con `nbconvert`, ambos ya instalados en `.venv`.

## Technical Context

**Language/Version**: Python 3.13.3 (`.venv/bin/python`)

**Primary Dependencies**: pandas 3.1.1, numpy 2.5.5, scipy 1.18.1, scikit-learn 1.9.1 (para verificación independiente), nbformat 5.11.1 (construcción del notebook), nbconvert 7.17.2 (ejecución de prueba), ipykernel 7.4.0, matplotlib 3.11.2 (opcional, para gráficas)

**Storage**: archivos en el repositorio. Salida: `3-probabilidad-estadistica/resumen/<tema>/<slug>.ipynb`. Entradas: `3-probabilidad-estadistica/resumen/`, `GLOSSARY.md`, `3-probabilidad-estadistica/assets/`.

**Testing**: ejecución end-to-end del notebook generado con `nbconvert --execute` (sin errores y con todas las `assert` pasando), más una prueba de humo en `tests/` que corre `tests/run.sh` sobre el tema de Bayes.

**Target Platform**: macOS local (desarrollo), con el kernel `python3` de `.venv`.

**Project Type**: skill de plugin para Claude Code (`skills/<nombre>/`) que produce archivos `.ipynb`.

**Performance Goals**: no aplica como requisito de latencia; la ejecución de un notebook de tema debe terminar en menos de un minuto en el equipo local.

**Constraints**: el lenguaje de los ejemplos es Python y el procesamiento de tablas usa pandas (requisito del usuario). Las discrepancias del glosario se resuelven con la fórmula canónica. No se editan `GLOSSARY.md`, `GLOSSARY-MAP.md`, `specs/` ni `.specify/`.

**Scale/Scope**: un tema por invocación; 6 temas en `resumen/` (01 a 05b). Un notebook de tema tiene entre 15 y 25 celdas.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

`.specify/memory/constitution.md` sigue siendo la plantilla sin rellenar: no define principios ni gates ejecutables. No hay violaciones que justificar. Se anota como hallazgo: el proyecto no tiene constitución ratificada, así que este plan se evalúa sólo contra las reglas de `CLAUDE.md` y contra la spec. Re-evaluado tras Phase 1: sin cambios.

Reglas de `CLAUDE.md` verificadas:
- La skill se ubica en `skills/resumen-ipynb/` (convención de §1).
- No se escribe en `specs/` ni en `.specify/` (FR-014).
- No se edita el glosario (FR-013); los términos faltantes se marcan como pendientes (FR-012).
- Sólo se invoca por comando (§2 y FR-016 de la spec).

## Project Structure

### Documentation (this feature)

```text
specs/002-resumen-skill-ipynb/
├── plan.md                    # Este archivo
├── research.md                # Phase 0
├── data-model.md              # Phase 1
├── quickstart.md              # Phase 1
├── contracts/
│   └── skill-interface.md     # Phase 1: invocación, entradas, salidas y errores
├── checklists/
│   └── requirements.md
└── spec.md
```

### Source Code (repository root)

```text
skills/resumen-ipynb/
├── SKILL.md                   # Flujo: resolver tema, leer glosario, construir, ejecutar, reportar
└── scripts/
    ├── build_notebook.py      # Construye el .ipynb (nbformat 4) desde una lista de celdas
    └── execute_check.sh       # Ejecuta el notebook con nbconvert y falla si alguna celda falla

3-probabilidad-estadistica/resumen/<tema>/
└── <slug>.ipynb               # Salida generada (p. ej. 02-reglas-y-bayes/bayes.ipynb ya existe)

tests/
└── resumen-ipynb.sh           # Prueba de humo: genera y ejecuta el notebook de un tema
```

**Structure Decision**: la skill vive en `skills/resumen-ipynb/` porque el plugin `harness` detecta las carpetas nuevas sin enlace (CLAUDE.md §1). Los notebooks se guardan junto al resumen del tema (clarificación de la sesión 2026-12-03). El script de construcción se separa de `SKILL.md` para que el notebook se genere de forma repetible y la prueba de humo no dependa del modelo.

## Complexity Tracking

> Sin violaciones de constitución que justificar.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| — | — | — |
