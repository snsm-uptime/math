# Contract: estructura de `code/act4/act4.ipynb`

El notebook es la única interfaz de la feature: lo lee y ejecuta el profesor. Este contrato fija lo que debe contener para que se pueda validar automáticamente (ver [../quickstart.md](../quickstart.md)).

## Formato

- nbformat 4, kernel `python3`, guardado **con salidas** tras ejecutarse desde kernel limpio.
- Texto en español; términos de `GLOSSARY.md`; ningún término de `_Evitar_` en celdas markdown (por ejemplo "Accuracy", "Recall", "Overfitting", "p-value").
- Ruta de datos relativa: `assets/galaxy_zoo2_trimmed.csv` (el notebook se ejecuta con `code/act4/` como directorio de trabajo).
- Semilla única `RANDOM_STATE = 42` definida en la celda de imports.

## Encabezados obligatorios (en este orden)

```text
# Actividad 4 — Clasificación morfológica de galaxias (Galaxy Zoo)
## 0. Preparación (imports, semilla, rutas)
## 1. Carga de datos
### 1.a Cargar el dataset
## 2. Análisis exploratorio (EDA)
### 2.a Distribución de la variable objetivo
### 2.b Relaciones entre variables
### 2.c Correlaciones y redundancias
## 3. Preprocesamiento
### 3.a.i Escalado de variables
### 3.a.ii Tratamiento de valores atípicos
### 3.a.iii Selección de variables (y codificación del target)
## 4. Reducción de dimensionalidad
### 4.a Aplicar PCA
### 4.b Varianza explicada
### 4.c Comparación con y sin PCA
## 5. Modelado
### 5.a Modelos adecuados y justificación
### 5.b Entrenamiento y evaluación de modelos
### 5.c Comparación y modelo final
## 6. Evaluación
### 6.a Métricas: definición, elección y aplicación
## 7. Conclusión
### 7.a Comparación de resultados
### 7.b Justificación del modelo final
### 7.c Papel de PCA e interpretabilidad
```

La partición estratificada entrenamiento/prueba va al inicio de la sección 3 (antes de 3.a.i), porque todo ajuste posterior usa sólo entrenamiento.

## Bloques obligatorios

| Bloque | Dónde | Forma |
|---|---|---|
| Conclusión de fase | Última celda de cada sección `## 1`–`## 7` | Markdown que empieza por `**Decisión:**` y contiene `**Justificación:**`, citando una salida de la fase |
| Fórmula + lectura | Primera aparición de cada método o métrica de research.md D9 | `$$ … $$` seguido de tabla `Símbolo \| Lectura \| Significado` |
| Funciones de modelado | 0 | `construir_modelos`, `construir_pipeline`, `evaluar`, sin datos |
| Métrica principal | 2.a | Celda de código `METRICA_PRINCIPAL = …` precedida de su motivo breve |
| Referencia trivial | 5.b | Fila "Referencia (clase mayoritaria)" en la tabla comparativa |
| Tabla comparativa | Se crea en 4.c, se amplía en 5.b y se repite en 7.a | DataFrame en formato largo: una fila por modelo × variante, con columna `variante` que toma exactamente `"seleccionadas sin PCA"`, `"13 sin PCA"`, `"con PCA"` |
| Vista de variantes | 4.c y 7.a | Tabla pivotada: una fila por modelo, una columna por variante (métrica principal, media ± desviación), `Δ selección` = seleccionadas sin PCA − 13 sin PCA, `Δ PCA` = con PCA − 13 sin PCA; más un gráfico de barras agrupadas por modelo con la desviación como barra de error. Una diferencia menor que la desviación entre pliegues se lee como empate |
| Evaluación en prueba | 6.a | Matriz de confusión + curva ROC + informe de métricas del modelo final, una sola vez |

## Errores

| Caso | Comportamiento esperado |
|---|---|
| CSV no encontrado | La celda de carga falla con `FileNotFoundError` que indica la ruta esperada; no se inventan datos |
| Falta `seaborn` | Falla el import en la celda 0; quickstart indica cómo instalarlo |
