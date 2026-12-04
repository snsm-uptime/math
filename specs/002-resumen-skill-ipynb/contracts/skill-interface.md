# Contract: invocación de `resumen-ipynb`

## Invocación

```text
/resumen-ipynb <tema> [--overwrite]
```

- `<tema>`: nombre de carpeta en `3-probabilidad-estadistica/resumen/` (p. ej. `02-reglas-y-bayes`). Obligatorio.
- `--overwrite`: sólo lo pasa la skill después de que el lector confirme que quiere reemplazar un notebook existente (FR-015).

Sin argumentos, la skill lista los temas válidos y se detiene.

## Entradas

- Carpeta del tema y su Markdown principal.
- `GLOSSARY.md` (raíz).
- Datos de `3-probabilidad-estadistica/assets/` cuando el tema los use (p. ej. `heights_data.csv`).

## Salida

- Un archivo `3-probabilidad-estadistica/resumen/<tema>/<slug>.ipynb` en formato nbformat 4 con kernel `python3`.
- Reporte al lector: ruta completa, resultado de `execute_check.sh`, términos pendientes de glosario y si se usó `/qna-ipynb`.

## Orden de celdas del notebook

1. Título y definición (markdown).
2. Mapa de conocimientos: enlaces relativos a los Markdown del tema.
3. Glosario del tema: tabla de términos canónicos.
4. Teoría: fórmulas en `$$ ... $$`, cada una con su nombre.
5. Guía para leer las fórmulas: tabla `Símbolo | Lectura | Significado | Python`.
6. Ejemplo en Python con pandas (celdas de código con `assert` de referencia y `np.isclose(rtol=0.01)`).
7. Cuándo usar esta fórmula o distribución (markdown).
8. Preguntas de validación (markdown; respuesta en celda aparte).

## Errores

| Caso | Comportamiento |
|------|----------------|
| `<tema>` no existe | Lista los temas válidos y se detiene. No crea archivos. |
| Notebook existe y no hay `--overwrite` | Código de salida distinto de cero; la skill pregunta al lector. |
| Una celda falla en `execute_check.sh` | El notebook queda marcado `fallido`; se reporta la celda y el error. No se entrega como correcto. |
| Término no está en `GLOSSARY.md` | Se marca "término pendiente de glosario"; no se define en el notebook. |
