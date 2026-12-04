---
name: resumen-ipynb
description: Genera el notebook .ipynb de un tema del resumen de probabilidad y estadística (3-probabilidad-estadistica/resumen/<tema>/), con términos de GLOSSARY.md, lectura de fórmulas, ejemplo en pandas y preguntas de validación. Sólo se invoca con el comando /resumen-ipynb <tema>.
disable-model-invocation: true
---

# resumen-ipynb

Invocación: `/resumen-ipynb <tema> [--overwrite]`. `<tema>` es una carpeta de `3-probabilidad-estadistica/resumen/` (p. ej. `02-reglas-y-bayes`). Sin argumento, lista los temas válidos y se detiene.

## Flujo

1. **Resolver el tema.** Ejecuta `.venv/bin/python skills/resumen-ipynb/scripts/build_notebook.py <tema>`. Si sale con código 2, muestra la lista de temas y para. No crees archivos.
2. **Leer el glosario.** `GLOSSARY.md` lo lee `scripts/glosario.py` dentro de `build_notebook.py`. Usa sólo términos canónicos; nunca un término de `_Evitar_` fuera de una nota.
3. **Construir.** Si el notebook ya existe, el script sale con código 3. Pregunta al lector si quiere reemplazarlo. Sólo si responde que sí, vuelve a ejecutar con `--overwrite`. Nunca lo añadas sin confirmación.
4. **Ejecutar.** `skills/resumen-ipynb/scripts/execute_check.sh <ruta del .ipynb>`. Si falla, marca el notebook como `fallido`, muestra la celda y el error, y no lo entregues como correcto.
5. **Reportar.** Entrega la ruta completa, el resultado de `execute_check.sh`, los términos marcados como "término pendiente de glosario" y si se usó `/qna-ipynb`.

## Celdas

Las celdas salen del contenido del tema: título y mapa de conocimientos, glosario del tema, fórmulas con su nombre, guía de símbolos, ejemplo en pandas, cuándo usar y preguntas de validación. El ejemplo numérico viene de `skills/resumen-ipynb/ejemplos/<tema>.json`. Si el tema no tiene ese archivo, el notebook lo marca como pendiente y no inventa valores.

## Reglas

- Las preguntas de validación se resuelven con `/qna-ipynb`. Delega esa resolución y no reimplementes su lógica.
- No edites `GLOSSARY.md` ni `GLOSSARY-MAP.md` (FR-013).
- No escribas en `specs/` ni en `.specify/` (FR-014).
- Los notebooks se escriben en `3-probabilidad-estadistica/resumen/<tema>/`.
