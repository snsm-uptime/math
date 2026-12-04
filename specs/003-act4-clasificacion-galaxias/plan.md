# Implementation Plan: Actividad 4 — clasificación de galaxias por morfología

**Branch**: `003-act4-clasificacion-galaxias` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/003-act4-clasificacion-galaxias/spec.md`

## Summary

Escribir `code/act4/act4.ipynb`, hoy vacío, como un notebook ejecutado que recorre las siete fases del enunciado (`420-Modelos-de-Machine-Learning.pdf`) sobre `galaxy_zoo2_trimmed.csv` y justifica cada decisión con una salida visible, según `comentario-profesor.md`. Cada método y métrica lleva su fórmula en LaTeX y una tabla de lectura de símbolos (FR-025). Las decisiones que dependen de los datos (métrica principal, variables, valores atípicos, número de componentes, modelo final) no se fijan en este plan: el plan fija el procedimiento y el criterio con que el notebook las toma (ver [research.md](research.md)).

Antes del notebook, `domain-modeling` añade a `GLOSSARY.md` los términos que faltan (FR-026). Esta fase de plan no edita el glosario; lo hace la primera tarea de implementación.

## Technical Context

**Language/Version**: Python 3.13.3 (`.venv` del repositorio)

**Primary Dependencies**: pandas 3.1.1, numpy 2.5.5, matplotlib 3.11.2, scikit-learn 1.9.1, seaborn (falta en `.venv`; se instala en la tarea de preparación), nbformat 5.11.1, nbconvert 7.17.2, nbclient 0.11.0, ipykernel 7.4.0

**Storage**: ficheros; entrada `code/act4/assets/galaxy_zoo2_trimmed.csv` (sólo lectura), salida `code/act4/act4.ipynb`

**Testing**: ejecución completa con `jupyter nbconvert --to notebook --execute --inplace` desde kernel limpio, más un script de comprobación de estructura (ver [contracts/notebook-structure.md](contracts/notebook-structure.md) y [quickstart.md](quickstart.md))

**Target Platform**: Jupyter local (macOS), kernel `python3`

**Project Type**: notebook de análisis (entregable académico)

**Performance Goals**: ejecución completa en menos de 5 minutos en un portátil (11 787 filas; rejillas de hiperparámetros pequeñas)

**Constraints**: `random_state=42` en toda partición y modelo; escalado y PCA ajustados sólo con entrenamiento (dentro de `Pipeline`); conjunto de prueba usado una sola vez; texto en español con términos de `GLOSSARY.md`

**Scale/Scope**: 1 notebook, 7 fases, 17 subapartados, 4 modelos + referencia trivial, cada uno con y sin PCA

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

`.specify/memory/constitution.md` sigue siendo la plantilla sin rellenar: no define principios ni gates. Se aplican como gates las reglas de `AGENTS.md` que afectan a esta feature:

| Gate | Estado |
|------|--------|
| Sólo `domain-modeling` edita `GLOSSARY.md` | Cumple: FR-026 se ejecuta como tarea con `domain-modeling`; este plan no toca el glosario |
| Términos canónicos del glosario, nunca los de `_Evitar_` | Cumple: el plan y los artefactos usan "tasa de aciertos", "sensibilidad", "sobreajuste"… |
| Nada se escribe bajo `specs/` fuera de Spec Kit | Cumple |
| Trabajo en rama de feature, sin publicar fuera del repo | Cumple: rama `003-act4-clasificacion-galaxias` |

Re-check post-diseño: sin cambios; no hay violaciones.

## Project Structure

### Documentation (this feature)

```text
specs/003-act4-clasificacion-galaxias/
├── plan.md              # Este fichero
├── research.md          # Fase 0: decisiones y criterios
├── data-model.md        # Fase 1: datos, variables y objetos del análisis
├── quickstart.md        # Fase 1: cómo ejecutar y validar el notebook
├── contracts/
│   └── notebook-structure.md   # Fase 1: estructura obligatoria de celdas
└── tasks.md             # Fase 2 (/speckit-tasks)
```

### Source Code (repository root)

```text
code/act4/
├── act4.ipynb                       # entregable (se reescribe entero)
└── assets/                          # sólo lectura
    ├── 420-Modelos-de-Machine-Learning.pdf
    ├── comentario-profesor.md
    └── galaxy_zoo2_trimmed.csv

GLOSSARY.md                          # se amplía vía domain-modeling (FR-026)
```

**Structure Decision**: un único notebook autocontenido en `code/act4/`. No se crea código auxiliar fuera del notebook: el profesor recibe sólo el `.ipynb` y debe poder ejecutarlo con la carpeta `assets/` al lado. El notebook se genera celda a celda y se ejecuta con nbconvert para guardar las salidas.

## Complexity Tracking

Sin violaciones que justificar.
