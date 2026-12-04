# Data Model: Skill de resumen en notebooks

Las entidades salen de la sección Key Entities de `spec.md`. No hay base de datos: los datos son archivos del repositorio.

## Tema

- **Identidad**: nombre de la carpeta en `3-probabilidad-estadistica/resumen/` (p. ej. `02-reglas-y-bayes`). Único.
- **Contenido**: un Markdown principal (`NN-<tema>.md`) y sub-notas (`NN-<subtema>.md`).
- **Relación**: un Tema tiene 0..n Fórmulas leídas y 0..n Preguntas de validación. Puede tener 0..1 notebook de resumen.

## Fórmula leída

- **Campos**: `nombre` (canónico de `GLOSSARY.md`), `expresion` (LaTeX), `simbolos` (lista de Símbolo), `equivalente_python` (texto).
- **Símbolo** (dentro de Fórmula leída): `simbolo` (p. ej. `P(A|B)`), `nombre_canonico` (p. ej. "Probabilidad a posteriori"), `significado` (una frase), `python` (p. ej. `p_a_dado_b`).
- **Regla**: todo símbolo de la expresión aparece en `simbolos`. El `nombre_canonico` debe existir en `GLOSSARY.md`; si no existe, se marca "término pendiente de glosario" (FR-012).

## Término canónico

- **Fuente**: `GLOSSARY.md`, encabezado en negrita.
- **Campos**: `nombre`, `definicion`, `evitar` (lista de `_Evitar_`), `nota` (opcional, p. ej. erratas de los apuntes).
- **Regla**: el texto generado nunca usa un valor de `evitar` fuera de una nota que lo nombra (FR-004).

## Pregunta de validación

- **Campos**: `enunciado`, `respuesta_esperada`, `tema`.
- **Regla**: si el lector pide resolverla, se delega a `/qna-ipynb` (FR-010).

## Notebook de resumen (salida)

- **Ruta**: `3-probabilidad-estadistica/resumen/<tema>/<slug>.ipynb`.
- **Orden de celdas**: definido en `contracts/skill-interface.md`.
- **Estados**: `nuevo` (no existe), `existente` (requiere confirmación), `ejecutado` (pasó `execute_check.sh`), `fallido` (no se entrega como correcto).
