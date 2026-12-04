# Quickstart: validar `code/act4/act4.ipynb`

## Requisitos

```bash
source .venv/bin/activate
.venv/bin/pip install seaborn          # una vez (research.md D11)
```

## 1. Ejecutar desde kernel limpio (SC-001)

```bash
cd code/act4
jupyter nbconvert --to notebook --execute --inplace \
  --ExecutePreprocessor.timeout=600 act4.ipynb
```

Esperado: termina sin error en menos de 5 minutos y el fichero queda guardado con salidas.

## 2. Comprobar la estructura (SC-002, SC-003, SC-005, SC-008)

Comprobar con un script corto (nbformat) contra [contracts/notebook-structure.md](contracts/notebook-structure.md):

- Los 7 encabezados `##` de fase y los 17 `###` de subapartado existen, en orden.
- Cada sección `## 1`–`## 7` termina en una celda con `**Decisión:**` y `**Justificación:**`.
- Ninguna celda de código tiene salida de tipo `error`.
- Hay al menos 19 bloques `$$` (uno por método o métrica de research.md D9), cada uno seguido de una tabla con cabecera `Símbolo | Lectura | Significado`.
- La tabla comparativa contiene la referencia trivial y al menos 4 modelos, cada uno con las 3 variantes (`seleccionadas sin PCA`, `13 sin PCA`, `con PCA`).
- La vista de variantes (4.c y 7.a) tiene una fila por modelo, una columna por variante y las columnas `Δ selección` y `Δ PCA`, y va acompañada de un gráfico de barras agrupadas con barras de error.

## 3. Comprobar el vocabulario (FR-001)

```bash
grep -oiE '"[^"]*\b(accuracy|recall|overfitting|underfitting|p-value|true positive)\b' code/act4/act4.ipynb
```

Esperado: sólo aparecen dentro de celdas de código (nombres de funciones de scikit-learn como `recall_score`), nunca en texto markdown.

## 4. Revisión manual (SC-004, SC-006, SC-007)

- Leer sólo las celdas markdown: se entiende qué se hizo y por qué en cada fase.
- Marcar las 9 decisiones de SC-004 y localizar su párrafo de justificación.
- Para cada cifra citada en el texto (proporción de clases, varianza explicada, métricas), localizar la salida que la produce y comprobar que coincide.
