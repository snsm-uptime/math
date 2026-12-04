# Data Model: Actividad 4 — clasificación de galaxias

## Galaxia (fila de `galaxy_zoo2_trimmed.csv`)

| Campo | Tipo | Grupo | Significado | Notas |
|---|---|---|---|---|
| `petromag_u`, `petromag_g`, `petromag_r`, `petromag_i`, `petromag_z` | float | Brillo | Magnitud de Petrosian en las bandas u, g, r, i, z del SDSS (menor = más brillante) | Muy correlacionadas entre sí (r hasta 0,996) |
| `petror50_r` | float | Tamaño | Radio que contiene el 50 % de la luz en banda r (segundos de arco) | > 0 |
| `petror90_r` | float | Tamaño | Radio que contiene el 90 % de la luz en banda r | > 0; r = 0,92 con `petror50_r` |
| `concentration` | float | Forma | `petror90_r / petror50_r` | Derivada (no lineal) de los radios |
| `devab_r` | float | Forma | Relación de ejes b/a del ajuste de de Vaucouleurs | En (0, 1] |
| `u_g`, `g_r`, `r_i`, `i_z` | float | Color | Diferencia de magnitudes entre bandas consecutivas | Combinación lineal exacta de las magnitudes |
| `target` | str | Objetivo | Morfología: `spiral` o `elliptical` | Codificada como `y`: `spiral` = 1, `elliptical` = 0 |

Reglas de validación (fase 1 y 3.a.ii): sin faltantes; sin duplicados; radios > 0; `devab_r` en (0, 1]; `target` sólo con los dos valores. Una fila que las incumple es error de medida; un valor extremo que las cumple es información real.

## Objetos del análisis

| Objeto | Se crea en | Contenido | Relación |
|---|---|---|---|
| `X_train`, `X_test`, `y_train`, `y_test` | 3.a (antes de cualquier ajuste) | Partición 80/20 estratificada, `random_state=42` | Todo ajuste usa sólo entrenamiento |
| Conjunto de variables seleccionadas | 3.a.iii | Subconjunto de las 13, decidido con D3 | Entrada de la variante "seleccionadas sin PCA"; las 13 escaladas alimentan las variantes "13 sin PCA" y "con PCA" |
| PCA ajustado | 4.a | Componentes y varianza explicada sobre las 13 variables escaladas | Entrada de los modelos "con PCA" |
| Modelo candidato | 4.c (y 5.b para la referencia y los modelos con pesos balanceados) | Pipeline (escalado → [PCA] → clasificador) con nombre, variante y métricas de validación cruzada (media y desviación, entrenamiento y validación) | Una fila de la tabla comparativa |
| Tabla comparativa | 4.c, ampliada en 5.b, repetida en 7.a | Una fila por modelo candidato; columnas: modelo, variante, métrica principal, resto de métricas, diferencia entrenamiento − validación | Base de la elección del modelo final |
| Vista de variantes | 4.c y 7.a | Pivote de la tabla comparativa: modelo × variante con la métrica principal, `Δ selección` y `Δ PCA` | Evidencia de la conclusión de la fase 4 y de 7.c |
| Modelo final | 5.c | Candidato elegido, reajustado (con rejilla pequeña) sobre todo el entrenamiento | Se evalúa una sola vez en prueba (6.a) |
| Decisión justificada | final de cada fase | Decisión + salida del notebook que la sostiene | Una por cada una de las 9 decisiones de SC-004 |

## Flujo de estados de los datos

```text
CSV crudo → validado (fase 1) → partición estratificada (3.a)
  ─┬→ [variables seleccionadas] → escalado → clasificador          (seleccionadas sin PCA)
   ├→ [13 variables]           → escalado → clasificador          (13 sin PCA)
   └→ [13 variables]           → escalado → PCA(k) → clasificador (con PCA)
  → validación cruzada en entrenamiento (4.c y 5.b) → modelo final (5.c) → prueba una vez (6.a)
```
