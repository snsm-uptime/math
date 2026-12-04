---
name: teacher
description: Genera el notebook .ipynb de un tema del resumen de probabilidad y estadística (3-probabilidad-estadistica/resumen/<tema>/), con términos de GLOSSARY.md, lectura de fórmulas, ejemplo en pandas y preguntas de validación. Sólo se invoca con el comando /teacher <tema>.
disable-model-invocation: true
---

# teacher

Invocación: `/teacher <tema> [--overwrite]`. `<tema>` es una carpeta de `3-probabilidad-estadistica/resumen/` (p. ej. `02-reglas-y-bayes`). Sin argumento, lista los temas válidos y se detiene.

## Flujo

1. **Resolver el tema.** Ejecuta `.venv/bin/python skills/teacher/scripts/build_notebook.py <tema>`. Si sale con código 2, muestra la lista de temas y para. No crees archivos.
2. **Leer el glosario.** `GLOSSARY.md` lo lee `scripts/glosario.py` dentro de `build_notebook.py`. Usa sólo términos canónicos; nunca un término de `_Evitar_` fuera de una nota.
3. **Términos nuevos.** Si el notebook marca "término pendiente de glosario", añade esos términos al glosario llamando a `harness:domain-modeling`. Es el único escritor de `GLOSSARY.md`; esta skill no lo edita directamente. Después vuelve a construir el notebook para que use la definición ya registrada.
4. **Construir.** Si el notebook ya existe, el script sale con código 3. Pregunta al lector si quiere reemplazarlo. Sólo si responde que sí, vuelve a ejecutar con `--overwrite`. Nunca lo sobrescribas sin confirmación.
5. **Ejecutar.** `skills/teacher/scripts/execute_check.sh <ruta del .ipynb>`. Si falla, marca el notebook como `fallido`, muestra la celda y el error, y no lo entregues como correcto.
6. **Reportar.** Entrega la ruta completa, el resultado de `execute_check.sh`, los términos añadidos al glosario, los que siguen pendientes y si se usó `/qna-ipynb`.

## Celdas

Las celdas salen del contenido del tema: título y mapa de conocimientos, glosario del tema, fórmulas con su nombre, guía de símbolos, ejemplo en pandas, cuándo usar y preguntas de validación. El ejemplo numérico viene de `skills/teacher/ejemplos/<tema>.json`. Si el tema no tiene ese archivo, el notebook lo marca como pendiente y no inventa valores.

## Reglas

- Las preguntas de validación se resuelven con `/qna-ipynb`. Delega esa resolución y no reimplementes su lógica.
- `GLOSSARY.md` y `GLOSSARY-MAP.md` sólo los escribe `harness:domain-modeling`. Nunca los edites desde esta skill.
- No escribas en `specs/` ni en `.specify/`.
- Los notebooks se escriben en `3-probabilidad-estadistica/resumen/<tema>/`. Si el tema tiene más de 5 notas de contenido (sin contar las de preguntas), se crea la subcarpeta `<tema>/<slug>/` y el notebook va ahí.
