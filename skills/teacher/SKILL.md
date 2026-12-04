---
name: teacher
description: Genera el resumen segmentado de un tema del repositorio (una carpeta por bloque, una nota por concepto, preguntas de validación, glosario de notas, notación, discrepancias y comprobación final) y los notebooks ejecutables de ejemplos, con términos de GLOSSARY.md. Sólo se invoca con el comando /teacher <tema>.
disable-model-invocation: true
---

# teacher

Invocación: `/teacher <carpeta> [--overwrite]`. `<carpeta>` es cualquier ruta a una carpeta no vacía. Sin argumento, lista los temas válidos (`build_notebook.py` sin carpeta existente) y se detiene.

La salida es un **resumen segmentado** en `<carpeta>/resumen/`, con la estructura de `3-probabilidad-estadistica/resumen/`. Esa estructura está fijada en `references/estructura-resumen.md`: léela antes de escribir. Un único archivo `<slug>-resumen.md` no es la salida de esta skill.

La skill sólo usa el material que ya tiene la carpeta. No inventa notas, valores ni ejemplos. Lee todos los archivos de la carpeta y de sus subcarpetas (incluida `assets/`): `md`, `txt`, `ipynb`, `csv`, `xlsx`, `docx`, `pptx`, `pdf` e imágenes con OCR. Ignora ocultos, `.ipynb_checkpoints` y la propia `resumen/`. Los formatos binarios antiguos (`.ppt`, `.doc`, `.xls`) se listan en `00-leeme/` con el motivo.

## Flujo

1. **Leer la carpeta.** `.venv/bin/python skills/teacher/scripts/contexto.py <carpeta> --volcar <scratch>/texto`. Lee el volcado entero. En los `.ipynb`, la prosa de las celdas markdown lleva las fórmulas en LaTeX; el texto del PDF suele perder los símbolos, así que toma las fórmulas del notebook cuando existan en ambos.
2. **Comprobar si ya hay resumen.** Si `<carpeta>/resumen/` ya tiene segmentos, pregunta al lector si quiere rehacerlo. Sólo con un sí reescribe archivos existentes. Nunca borres un resumen sin confirmación.
3. **Planear los segmentos.** Agrupa el material en 4 a 9 segmentos, uno por bloque del apunte, en el orden en que se estudian. Asigna a cada uno una prioridad (P1, P2, P3). Lista los conceptos de cada segmento: cada concepto será una nota.
4. **Términos.** Lee `GLOSSARY.md` (y `GLOSSARY-MAP.md` si existe). Usa sólo términos canónicos; un término de `_Evitar_` sólo aparece al citar el material ("(en el material, *Overfitting*)") o en discrepancias. Si un concepto central no está en el glosario, llama a `harness:domain-modeling` para añadirlo antes de escribir. Es el único escritor de `GLOSSARY.md`.
5. **Escribir los segmentos.** Por cada segmento: nota de carpeta, una nota por concepto con el esquema de la referencia (Definición, Fórmula, Lectura en palabras, Símbolos, Ejemplo, Cuándo usar, Cuándo no usar) y una nota de preguntas de validación con respuesta oculta. Después escribe `00-leeme/`, `NN-glosario-notacion/`, `NN-discrepancias/` y `NN-comprobacion-final/`.
6. **Notas del glosario.** `.venv/bin/python skills/teacher/scripts/glosario_notas.py <carpeta>/resumen --seccion "<sección>"` por cada sección de `GLOSSARY.md` que el tema posee. Crea los esqueletos y el índice, y calcula "Aparece en". Completa cada sección marcada `<!-- completar -->` con el material del tema. Vuelve a ejecutarlo al final para refrescar "Aparece en".
7. **Verificar.** `.venv/bin/python skills/teacher/scripts/verificar_resumen.py <carpeta>/resumen`. Corrige todos los `ERROR` y vuelve a ejecutar hasta que salga con código 0. Los `AVISO` se aceptan sólo en notas de código o de comparación, que no tienen definición propia.
8. **Notebooks de ejemplos.** Por cada segmento con `skills/teacher/ejemplos/NN-<segmento>.json`: `.venv/bin/python skills/teacher/scripts/build_notebook.py <carpeta>/resumen/NN-<segmento> --solo-ejemplos`, y después `skills/teacher/scripts/execute_check.sh <notebook>`. Si falla, marca el notebook como `fallido`, muestra la celda y el error, y no lo entregues como correcto. Un segmento sin JSON no lleva notebook: no inventes valores para crearlo.
9. **Reportar.** Entrega la ruta de `00-leeme/00-leeme.md`, la lista de segmentos, el resultado de `verificar_resumen.py` y de cada `execute_check.sh`, los términos añadidos al glosario, los que siguen pendientes y las discrepancias encontradas.

## Enlaces

Todo enlace usa el formato de Obsidian `[[resumen/<ruta>|Etiqueta]]`, relativo a la carpeta del tema, como en el resumen de referencia. Los bloques Waypoint usan el nombre de la nota sin ruta (`[[01-<concepto>]]`).

## Reglas

- Las preguntas de validación se resuelven paso a paso con `/qna-ipynb`; esta skill no reimplementa su lógica.
- `GLOSSARY.md` y `GLOSSARY-MAP.md` sólo los escribe `harness:domain-modeling`.
- No escribas en `specs/` ni en `.specify/`. Toda la salida va dentro de `<carpeta>/resumen/`.
- Los archivos generados (`resumen/`, `*-ejemplos.ipynb`) no se leen como fuente en la siguiente ejecución.
- `build_notebook.py` sin `--solo-ejemplos` sigue produciendo el resumen de un solo archivo de un segmento ya escrito. Sólo úsalo si el lector lo pide.
