# Implementation Plan: Resumen segmentado de probabilidad y estadística para IA

**Branch**: `001-probabilidad-estadistica-resumen` | **Date**: 2026-11-26 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-probabilidad-estadistica-resumen/spec.md`

## Summary

Producir un resumen de estudio en español, dividido en segmentos independientes, a partir del apunte `probabilidad-estadistica/assets/apuntes-probabilidad-y-estadistica.pdf`. Cada segmento lleva definición, fórmula con símbolos, ejemplo numérico, casos de uso (cuándo sí y cuándo no), y preguntas de validación con respuesta. El resumen incluye un glosario de notación, la documentación de las cuatro discrepancias del apunte (FR-008), un segmento de ajuste a una distribución con Q-Q plot y tests de bondad de ajuste (FR-011), fragmentos de Python por distribución (FR-009) y una comprobación final mixta (FR-010).

Enfoque técnico: documentación en Markdown dentro del vault de Obsidian existente (`probabilidad-estadistica/`). No hay código de aplicación. Las cifras de los ejemplos se verifican con Python una sola vez, fuera del resumen.

## Technical Context

**Language/Version**: Markdown (CommonMark con tablas GFM); fórmulas en LaTeX inline (`$...$`), compatible con Obsidian
**Primary Dependencies**: Ninguna en tiempo de ejecución. Para verificar cifras: Python 3 con la biblioteca estándar y `scipy` (sólo en verificación, no se incluye en el resumen salvo como referencia del apunte)
**Storage**: Archivos Markdown en el repo; ningún almacén de datos
**Testing**: Verificación manual con la sección de validación de `quickstart.md`, más una comprobación de terminología (ningún término de `_Evitar_` de `GLOSSARY.md`) y de cifras (script de verificación en el scratchpad, no commiteado)
**Target Platform**: Lectura en Obsidian o en cualquier visor de Markdown
**Project Type**: Documentación educativa (no es librería ni servicio)
**Performance Goals**: Cada segmento se lee y valida en menos de 30 minutos (SC-003)
**Constraints**: Terminología canónica de `GLOSSARY.md`: Precisión = VP / (VP + FP), Tasa de aciertos = (VP + VN) / total; fórmulas de la especificidad y de la regla de la suma corregidas según el glosario; test A/B con la fórmula agrupada del apunte (ver Clarifications de la spec)
**Scale/Scope**: 6 segmentos temáticos (US1 a US6) + índice + glosario de notación + discrepancias + comprobación final; aproximadamente 11 archivos

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

`.specify/memory/constitution.md` es todavía la plantilla sin rellenar (sin principios ni gates). No hay violaciones que evaluar. Se registra como deuda: sin constitución no hay gates formales; el cumplimiento se verifica contra `CLAUDE.md`/`AGENTS.md` (glosario, sin edición de `GLOSSARY.md` en esta fase).

**Re-check after Phase 1**: sin cambios; sigue sin gates.

## Project Structure

### Documentation (this feature)

```text
specs/001-probabilidad-estadistica-resumen/
├── plan.md              # Este archivo
├── research.md          # Phase 0: decisiones de formato y de verificación de cifras
├── data-model.md        # Phase 1: segmentos, conceptos, fórmulas, ejemplos, preguntas
├── quickstart.md        # Phase 1: guía de validación del resumen terminado
├── checklists/requirements.md
└── tasks.md             # Creado por /speckit-tasks, no por este comando
```

No se crea `contracts/`: el resumen no expone interfaces a usuarios ni a otros sistemas.

### Source Code (repository root)

```text
probabilidad-estadistica/
├── index.md                       # Índice existente; se enlaza el resumen desde aquí
└── resumen/
    ├── 00-leeme.md                # Cómo usar el resumen y orden de lectura
    ├── 01-fundamentos.md          # US1: incertidumbre, esperanza, varianza, covarianza
    ├── 02-reglas-y-bayes.md       # US2: regla de la suma, producto, Bayes
    ├── 03-metricas-clasificacion.md  # US3: matriz de confusión, precisión, sensibilidad, F1/Fβ, Macro/Micro F1
    ├── 04-distribuciones.md       # US4: binomial, normal, Poisson, uniformes, exponencial (+ Python)
    ├── 05-informacion-inferencia.md  # US5: entropía, entropía cruzada, Z-score, test A/B
    ├── 05b-ajuste-a-distribucion.md  # US6: H₀/H₁, KS, Anderson-Darling, Shapiro-Wilk, Q-Q plot
    ├── 06-glosario-notacion.md    # FR-004: símbolos de las fórmulas y su nombre en español
    ├── 07-discrepancias.md        # FR-008: las tres discrepancias del apunte
    └── 08-comprobacion-final.md   # FR-010: preguntas mixtas con respuestas

specs/001-probabilidad-estadistica-resumen/   # documentación de la feature (arriba)
```

**Structure Decision**: Un archivo por segmento, para cumplir FR-001 (cada segmento se lee por separado). El glosario, las discrepancias y la comprobación final van en archivos propios para que cada uno sea enlazable. Los archivos se numeran para ordenar la lectura en Obsidian. Se usa `probabilidad-estadistica/resumen/` y no la raíz porque el vault ya tiene su carpeta.

## Complexity Tracking

Sin violaciones de constitución que justificar (la constitución no tiene gates). No hay complejidad añadida fuera de los ocho archivos de la estructura.
