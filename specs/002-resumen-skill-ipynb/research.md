# Research: Skill de resumen en notebooks

Fuentes: `spec.md` (clarificaciones de 2026-12-03), `GLOSSARY.md`, `.venv` instalado, `3-probabilidad-estadistica/resumen/02-reglas-y-bayes/bayes.ipynb` (notebook de referencia), y la skill `qna-ipynb`.

## 1. Cómo construir el .ipynb

- **Decision**: construir con `nbformat` 5.11 desde un script (`build_notebook.py`) que recibe una lista de celdas.
- **Rationale**: ya está instalado en `.venv`; garantiza JSON nbformat 4 válido; evita errores de escape al escribir el JSON a mano.
- **Alternatives considered**: escribir el JSON a mano (frágil, sin validación); usar `jupytext` desde Markdown (dependencia nueva, no instalada).

## 2. Cómo comprobar que el notebook ejecuta

- **Decision**: `nbconvert --to notebook --execute` con el kernel `python3` de `.venv`, en `execute_check.sh`.
- **Rationale**: es el mismo mecanismo que usa `qna-ipynb` (Paso 4) y el notebook de Bayes tiene `kernelspec` de `.venv (3.13.3)`; falla si una celda lanza excepción o una `assert` no pasa (FR-008, SC-001).
- **Alternatives considered**: ejecutar las celdas con `exec` en Python (no detecta el kernel real ni las salidas).

## 3. Tolerancia de comparación con valores de referencia

- **Decision**: `np.isclose(calculado, referencia, rtol=0.01)` para cada valor de referencia.
- **Rationale**: la clarificación fijó "diferencia relativa de hasta 1%" (FR-007). `rtol` de NumPy es exactamente esa comparación.
- **Alternatives considered**: tolerancia absoluta 0.005 (descartada en la clarificación); igualdad exacta (rechazada por redondeo).

## 4. Dónde se guarda y qué pasa si ya existe

- **Decision**: `3-probabilidad-estadistica/resumen/<tema>/<slug>.ipynb`. Antes de escribir, `build_notebook.py` detecta el archivo existente y devuelve un código de salida que indica a la skill que pregunte al lector; nunca sobrescribe sin una bandera `--overwrite` que la skill sólo pasa tras confirmación.
- **Rationale**: FR-001 y FR-015; el repo ya tiene `bayes.ipynb` junto al resumen, así que el riesgo de borrar trabajo manual es real.
- **Alternatives considered**: sobrescribir siempre (riesgo de perder ediciones); guardar copia con fecha (acumula archivos, decisión rechazada en la clarificación).

## 5. Ruta desactualizada en `qna-ipynb` (riesgo de dependencia)

- **Finding**: el `SKILL.md` de `qna-ipynb` lee `probabilidad-estadistica/resumen/` y escribe en `probabilidad-estadistica/practicas/`. Esa carpeta raíz ya no existe; el curso vive en `3-probabilidad-estadistica/`. El plan de la skill nueva usa las rutas correctas.
- **Decision**: esta feature sólo invoca `/qna-ipynb` (FR-010) y no reimplementa su lógica. La corrección de rutas se registra como dependencia externa y no se hace aquí.
- **Rationale**: `qna-ipynb` vive fuera de la carpeta de esta feature; parchearla aquí mezclaría dos alcances.
- **Alternatives considered**: copiar la lógica de `qna-ipynb` dentro de la skill nueva (viola FR-010 y duplicaría la verificación).

## 6. Lectura del glosario

- **Decision**: leer `GLOSSARY.md` completo al inicio de cada ejecución; no existe `GLOSSARY-MAP.md`.
- **Rationale**: el glosario tiene 30 términos; cabe en contexto y evita mantener un índice que podría quedar desactualizado.
- **Alternatives considered**: índice por contexto (no aplica; hay un solo contexto).
