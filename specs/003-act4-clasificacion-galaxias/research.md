# Research: Actividad 4 — clasificación de galaxias

Fuentes: `code/act4/assets/420-Modelos-de-Machine-Learning.pdf` (enunciado), `code/act4/assets/comentario-profesor.md`, una exploración previa del CSV (2026-12-03) y la documentación de scikit-learn (`cross_validate`, vía Context7).

Por la aclaración del 2026-12-03, las decisiones que dependen de los datos no se fijan aquí. Para cada una, este documento fija el **criterio** que el notebook aplica y deja escrito lo que la exploración previa ya mostró, para que el plan sea realista. Las cifras finales salen del notebook (FR-024).

## Hechos de la exploración previa

| Hecho | Valor | Consecuencia para el notebook |
|---|---|---|
| Filas, faltantes, duplicados | 11 787, 0, 0 | No hace falta imputar ni deduplicar; se muestra igual (FR-006) |
| Clases | 9 404 `elliptical` (79,8 %), 2 383 `spiral` (20,2 %) | Partición estratificada; referencia trivial con tasa de aciertos ≈ 0,80 |
| Rango de la matriz de 13 variables | 9 | Los 4 colores son diferencias exactas de magnitudes (`u_g = petromag_u − petromag_g`, error máximo 0): hay 4 columnas sobrantes |
| Correlaciones \|r\| > 0,9 | magnitudes entre sí (0,90–0,996); `petror50_r`–`petror90_r` (0,92) | Redundancia fuerte en brillo y tamaño |
| `concentration` | = `petror90_r / petror50_r` | Relación no lineal: no la detecta la correlación, sí el análisis de definiciones |
| Atípicos por regla IQR (1,5) | 1 891 filas (16 %) con al menos uno; rangos físicamente plausibles | Eliminar 16 % de los datos no se justifica sin evidencia de error |
| Medianas por clase | espirales: radios mayores, `concentration` menor (2,29 vs 2,97), colores más azules (`g_r` 0,65 vs 0,90) | Forma y color separan; las magnitudes de brillo separan menos |

## Decisiones

### D1. Clase positiva

- **Decision**: `spiral` = 1, `elliptical` = 0 (orden alfabético de `LabelEncoder`, que coincide con lo buscado).
- **Rationale**: es la clase minoritaria; con un desbalance 80/20 es la que un modelo pierde con más facilidad, y las métricas de scikit-learn usan `pos_label=1` por defecto.
- **Alternatives considered**: `elliptical` positiva (haría que sensibilidad y F1 Score midieran la clase fácil).

### D2. Métrica principal de selección (FR-021)

- **Decision**: el notebook elige en 2.a, en cuanto la proporción de clases da la referencia trivial, aplicando este criterio (la justificación completa se desarrolla en 6.a): (1) mostrar la referencia trivial para que se vea que la tasa de aciertos no discrimina; (2) razonar el coste de cada error (FN = espiral no detectada, FP = elíptica marcada como espiral); (3) si ninguno de los dos errores es claramente más caro, usar una métrica que equilibre ambos sobre la clase positiva (F1 Score) y AUC como complemento independiente del umbral; si uno lo es, priorizar sensibilidad o precisión.
- **Rationale**: el enunciado (6.a) pide "métricas adecuadas" y el profesor evalúa la justificación, no la cifra. La decisión queda razonada con datos del propio notebook.
- **Alternatives considered**: fijar F1 Score de antemano (rechazado por la aclaración); tasa de aciertos (no informa con 80/20).
- **Orden de fases**: las fases 4 (4.c) y 5 ya necesitan la métrica para comparar modelos, pero el enunciado la pide en 6.a. Se respeta el orden del enunciado: 2.a fija `METRICA_PRINCIPAL` con una celda breve "Métrica principal (justificación completa en 6.a)" y una frase de motivo; 4.c y 5.b la usan; 6.a desarrolla fórmulas, alternativas y la evaluación en prueba.

### D3. Selección de variables (FR-012)

- **Decision**: criterio en dos pasos: (1) eliminar dependencias lineales exactas (comprobación de rango y de definiciones); (2) entre variables muy correlacionadas (\|r\| > 0,9), conservar la que mejor separa las clases según los boxplots y medianas por clase. El conjunto final lo decide el notebook con esas salidas.
- **Rationale**: las dependencias exactas no aportan información y vuelven inestables los coeficientes de la regresión logística; el resto de la redundancia es justamente lo que PCA debe tratar, así que se conserva un conjunto "sin PCA" interpretable y se deja a PCA el resto.
- **Alternatives considered**: usar las 13 variables (coeficientes no identificables); selección automática con regularización L1 (válida, pero menos explicable que la que se ve en el EDA; se menciona como alternativa en la conclusión).

### D4. Valores atípicos (FR-011)

- **Decision**: detectar con la regla IQR por variable, cuantificar por variable y por fila, y comparar los rangos con valores físicos plausibles. Criterio: eliminar sólo valores imposibles (p. ej. radios ≤ 0, `devab_r` fuera de (0, 1]); conservar los extremos plausibles.
- **Rationale**: la exploración previa muestra 16 % de filas con algún atípico y rangos plausibles; son galaxias reales grandes o brillantes, no errores. Eliminarlas sesgaría el modelo hacia galaxias "típicas".
- **Alternatives considered**: eliminar por IQR (pierde 16 % de los datos y sesga); recortar (winsorizar) (distorsiona la física; se reserva si un modelo sensible lo pidiera).

### D5. Escalado (FR-010)

- **Decision**: `StandardScaler` dentro de un `Pipeline` para regresión logística, SVM y PCA; sin escalado para árbol de decisión y random forest (se aplica igual por uniformidad del pipeline y se explica que no cambia sus cortes).
- **Rationale**: las variables tienen escalas muy distintas (radios hasta 36, colores < 4); la regresión logística regularizada, la SVM (distancias) y PCA (varianza) dependen de la escala; los árboles cortan por umbrales y son invariantes a transformaciones monótonas.
- **Alternatives considered**: `MinMaxScaler` (sensible a los atípicos que se conservan); `RobustScaler` (válido; se menciona).

### D6. Partición y validación

- **Decision**: `train_test_split` 80/20 estratificado, `random_state=42`. Comparación de modelos con `cross_validate` sobre entrenamiento, `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`, `return_train_score=True` para vigilar sobreajuste. Prueba usada una sola vez con el modelo final.
- **Rationale**: 2 383 espirales dan ≈ 380 por pliegue de validación, suficiente para estimar F1 Score; la diferencia entre métricas de entrenamiento y de validación diagnostica sobreajuste (FR-019).
- **Alternatives considered**: k = 10 (más coste, poca ganancia); validación simple (más varianza).

### D7. PCA (FR-015, FR-016)

- **Decision**: PCA sobre las 13 variables escaladas para mostrar la varianza explicada por componente y acumulada; el número de componentes se elige con el criterio de la varianza acumulada (umbral 95 %) contrastado con el codo del gráfico. Se compara cada modelo en tres variantes: variables seleccionadas sin PCA, las 13 variables escaladas sin PCA (comparación directa con PCA: mismo conjunto de entrada, sólo cambia la proyección) y PCA.
- **Rationale**: el problema que PCA resuelve aquí es la redundancia (rango 9 de 13, magnitudes con r ≈ 0,99). Se espera poca ganancia de rendimiento y una pérdida clara de interpretabilidad; el profesor evalúa que se explique, no que mejore.
- **Alternatives considered**: número fijo de componentes (sin justificar); PCA sobre las variables ya seleccionadas (oculta precisamente la redundancia que PCA debe mostrar).

### D8. Modelos (FR-017, FR-018)

- **Decision**: referencia trivial (`DummyClassifier(strategy="most_frequent")`), regresión logística, árbol de decisión, random forest y SVM (kernel RBF). `class_weight="balanced"` se prueba como variante sólo si, en la primera comparación, la sensibilidad de `spiral` en validación es menor que 0,70 o más de 0,15 por debajo de la especificidad en algún modelo; la decisión se justifica con esa salida. Rejilla pequeña (≤ 3 valores por hiperparámetro, `GridSearchCV`) sólo para el modelo final.
- **Rationale**: son los clasificadores del temario (`4-modelos-ml/resumen/`); van de lo más interpretable (logística, árbol) a lo más flexible (random forest, SVM), lo que permite justificar si la complejidad la piden los datos (FR-020).
- **Alternatives considered**: k vecinos y redes neuronales (fuera del temario); remuestreo SMOTE (fuera del temario; supuesto de la spec).

### D9. Fórmulas y lectura de símbolos (FR-025)

- **Decision**: cada método y métrica aparece la primera vez que se usa con: celda markdown con la fórmula en `$$ … $$` y tabla `Símbolo | Lectura | Significado`, con el nombre canónico de `GLOSSARY.md`. Lista: estandarización (z-score), correlación de Pearson, regla IQR, PCA (varianza explicada), regresión logística, entropía cruzada, impureza de Gini, ganancia de información, random forest (voto por mayoría), SVM (margen), validación cruzada k-fold, tasa de aciertos, sensibilidad, especificidad, precisión, F1 Score, macro F1 Score, curva ROC y AUC.
- **Rationale**: aclaración Q2 (opción C), mismo estilo que los notebooks de resumen del repositorio.

### D10. Glosario (FR-026)

- **Decision**: primera tarea de implementación: `domain-modeling` añade a `GLOSSARY.md` (sección "Modelos de machine learning" o una nueva "Preprocesamiento y reducción de dimensionalidad") al menos: análisis de componentes principales (PCA), componente principal, varianza explicada, escalado (término general; la estandarización es el escalado con Z-score, que ya existe en el glosario: relacionarlos, no duplicarlos), valor atípico, random forest. Términos ya presentes (z-score, validación cruzada k-fold, curva ROC…) no se tocan.
- **Rationale**: la fase de plan no puede editar el glosario; FR-026 exige que esté antes del notebook.

### D11. Entorno

- **Decision**: instalar `seaborn` en `.venv` (`.venv/bin/pip install seaborn`); es la herramienta que recomienda el profesor (`sns.heatmap`) y ya la usan los notebooks de ejemplo del curso.
- **Alternatives considered**: sólo matplotlib (funciona, pero se aleja de lo que pide el comentario).
