# Research: Resumen segmentado de probabilidad y estadística para IA

Fuente única: `probabilidad-estadistica/assets/apuntes-probabilidad-y-estadistica.pdf` (OBS Business School). Terminología: `GLOSSARY.md`.

No quedaron `NEEDS CLARIFICATION` abiertos en el plan. Las decisiones siguientes resuelven las preguntas técnicas del template.

## Decision: Formato Markdown con LaTeX inline, un archivo por segmento

- **Rationale**: FR-001 exige que cada segmento se lea por separado. Obsidian renderiza `$...$` y tablas GFM, y el vault ya existe.
- **Alternatives considered**: Un único PDF generado (requiere toolchain y no es enlazable); una sola página Markdown (no cumple la lectura independiente); notebook de Jupyter (el apunte ya tiene uno como referencia, pero el resumen es texto de estudio).

## Decision: Verificar cifras con Python fuera del resumen

- **Rationale**: Las cifras de los ejemplos (E[X] = 3.5, Bayes = 0.167, Z = 2, entropía = 2 bits, t ≈ −1.81, valor P ≈ 0.07) se calculan una vez en un script temporal en el scratchpad. El resumen no incluye el script.
- **Alternatives considered**: Confiar en cálculo a mano (riesgo de error); incluir tests en el repo (fuera de alcance: el resumen no es código).

## Decision: Test A/B con la fórmula agrupada del apunte

- **Rationale**: Así lo fijó la clarificación del 2026-11-26. Fórmula: `t = (p_A − p_B) / sqrt(p(1−p)(1/n_A + 1/n_B))`, con `p` la tasa global, `df = min(n) − 1 = 999` y valor P bilateral.
- **Alternatives considered**: z-test o Welch (descartados en la clarificación).

## Decision: Discrepancias del apunte y convenciones del glosario

- **Rationale**: FR-008 y `GLOSSARY.md` ya fijan: "Exactitud" para calidad de datos, "Precisión" para la métrica, especificidad = VN / (VN + FP), y regla de la suma general. Se respetan sin reabrir decisiones.
- **Alternatives considered**: Ninguna; ya registradas en el glosario.

## Decision: Términos faltantes del glosario

- **Rationale**: "Macro F1" y "Micro F1" aparecen en User Story 3 pero no tienen entrada en `GLOSSARY.md`. El plan no edita el glosario (regla de esta fase); se añaden con `domain-modeling` antes de `/speckit-tasks`.
- **Alternatives considered**: Definirlos en el resumen sin glosario (rompe SC-004).

## Decision: Python por distribución tomado del apunte

- **Rationale**: FR-009 pide fragmentos del apunte con explicación de cada línea clave. Se citan tal cual, sin ejecutarlos como parte de la spec (ver Assumptions).
- **Alternatives considered**: Reescribir el código (cambiaría la referencia).

## Decision: Precisión = VP / (VP + FP) (clarificación de la sesión 2026-11-26)

- **Rationale**: El notebook del curso (`310-s-Probabilidad-y-Estadistica-en-IA.ipynb`) define precisión así y usa `precision_score` de scikit-learn, que calcula lo mismo. La definición de (VP + VN) / total pasa a ser "Tasa de aciertos", con Accuracy en `_Evitar_`.
- **Impact**: La cifra de ejemplo VP=40, FP=10 da precisión 0.80 (no 0.85); el 0.85 corresponde a la Tasa de aciertos.
- **Alternatives considered**: Mantener la definición de accuracy en Precisión (descartada en la clarificación).

## Decision: Cuarta discrepancia del apunte (varianza de la aseguradora)

- **Rationale**: La solución escrita del notebook da Var(X) = 98 019 900 €²; el cálculo y la celda de código dan 99 000 000 €². Se documenta en `07-discrepancias.md` (FR-008) y no en el glosario, porque es un error de cálculo y no un término.
- **Alternatives considered**: Corregir el notebook (fuera de alcance: es la fuente).

## Decision: Micro F1 equivale a la Tasa de aciertos en multiclase

- **Rationale**: Con una sola etiqueta por caso, la suma de VP, FP y FN sobre todas las clases da la Tasa de aciertos. La spec decía que coincidía con precisión en binario; corregido en US3 y en el glosario.
- **Alternatives considered**: Ninguna; es una identidad matemática.

## Decision: Ajuste a una distribución como segmento propio (US6, P3)

- **Rationale**: Las celdas 66 y 67 del notebook cubren H₀/H₁, Kolmogorov-Smirnov, Anderson-Darling, Shapiro-Wilk y el Q-Q plot de alturas. Se usa `stats.probplot` y la columna "Height (cm)" de `heights_data.csv`, que está en `probabilidad-estadistica/assets/solved-notebook/`.
- **Alternatives considered**: Subsección de `04-distribuciones.md` (descartada en la clarificación).
