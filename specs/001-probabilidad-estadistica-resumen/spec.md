# Feature Specification: Resumen segmentado de probabilidad y estadística para IA

**Feature Branch**: `001-probabilidad-estadistica-resumen`

**Created**: 2026-11-26

**Status**: Draft

**Input**: User description: "Resumen segmentado de los apuntes probabilidad-estadistica/assets/apuntes-probabilidad-y-estadistica.pdf (Probabilidad y Estadística en IA, OBS Business School), con ejemplos, casos de uso para cada tema y una definición clara. Incluye un glosario de definiciones y nombres para leer correctamente las fórmulas matemáticas y entender cuándo usarlas, y preguntas con ejemplos para que el usuario valide su conocimiento. Usar la terminología de GLOSSARY.md (raíz del repo) y los términos en español."

## Clarifications

### Session 2026-11-26

- Q: ¿Debe el test A/B usar la fórmula agrupada del apunte, que el apunte llama "estadística t", con sus resultados (t ≈ −1.81, valor P ≈ 0.07, no se rechaza H₀ con umbral 0.05)? → A: Sí, usar la fórmula del apunte con df = min(n) − 1 y valor P bilateral; anotar que la etiqueta "estadística t" es un nombre impreciso.
- Q: ¿Debe "Precisión" significar VP / (VP + FP), como en el notebook y en scikit-learn, en lugar de (VP + VN) / total? → A: Sí, Precisión = VP / (VP + FP); el cociente de aciertos totales pasa a llamarse "Tasa de aciertos" (no "Precisión").
- Q: ¿Debe el material de ajuste a una distribución del notebook (Kolmogorov-Smirnov, Anderson-Darling, Shapiro-Wilk y Q-Q plot) entrar como nueva historia de usuario? → A: Sí, nueva historia P3 con su propio segmento.

## Contexto y público

El material de referencia es el apunte del curso "Probabilidad y Estadística en IA" (OBS Business School). Su público es un estudiante o profesional que se inicia en IA y necesita entender el lenguaje matemático de la probabilidad y la estadística para leer fórmulas y decidir qué herramienta aplicar. La terminología sigue el glosario canónico del repo (`GLOSSARY.md`) y usa términos en español.

## User Scenarios & Testing *(mandatory)*

Cada historia cubre un segmento del apunte y puede leerse y validarse por separado. Las prioridades siguen la dependencia conceptual: primero lo que sostiene a todo lo demás.

### User Story 1 - Fundamentos: incertidumbre, esperanza, varianza y covarianza (Priority: P1)

El lector quiere entender qué miden la esperanza, la varianza, la desviación estándar y la covarianza, y cuándo usar cada una. Cada concepto llega con una definición clara, su fórmula leída en palabras, un ejemplo numérico y un caso de uso.

**Why this priority**: Todas las demás secciones usan estos conceptos. Sin ellos, las fórmulas de distribuciones y métricas no se pueden leer.

**Independent Test**: Un lector sin experiencia previa resuelve un problema de esperanza (por ejemplo, el valor esperado de un dado de seis caras, 3.5) y elige correctamente entre varianza y covarianza para una situación dada.

**Acceptance Scenarios**:

1. **Given** la definición de esperanza y el ejemplo del dado, **When** el lector calcula E[X] para un dado justo, **Then** obtiene 3.5 y explica que es un promedio ponderado, no un resultado posible.
2. **Given** dos variables con la misma media pero distinta dispersión, **When** el lector compara sus varianzas, **Then** identifica cuál es más dispersa y explica que la desviación estándar tiene la misma unidad que la variable.
3. **Given** dos variables que tienden a crecer juntas, **When** el lector calcula o interpreta la covarianza, **Then** la clasifica como positiva y explica que indica una relación lineal directa.

---

### User Story 2 - Reglas de probabilidad y Teorema de Bayes (Priority: P1)

El lector quiere saber cuándo aplicar la regla de la suma, la regla del producto y el Teorema de Bayes, y cómo leer sus términos (a priori, a posteriori, marginal).

**Why this priority**: Bayes y las reglas básicas son la base del razonamiento probabilístico que usan los modelos de IA para actualizar creencias.

**Independent Test**: Con el ejemplo de cáncer y tabaquismo (P(Cáncer) = 0.10, P(Fumador) = 0.30, P(Fumador | Cáncer) = 0.50), el lector obtiene P(Cáncer | Fumador) ≈ 0.167 sin consultar el apunte.

**Acceptance Scenarios**:

1. **Given** dos eventos independientes A y B, **When** el lector calcula P(A ∩ B), **Then** aplica el producto P(A) × P(B).
2. **Given** los datos del ejemplo de cáncer y tabaquismo, **When** el lector aplica Bayes, **Then** obtiene 0.167 y lo interpreta como 16.7% de probabilidad de cáncer entre las personas fumadoras.
3. **Given** dos eventos A y B, **When** el lector usa la regla de la suma, **Then** aplica P(A ∪ B) = P(A) + P(B) − P(A ∩ B) y reconoce que, si son mutuamente excluyentes, el término de intersección es cero (ver Assumptions).

---

### User Story 3 - Métricas de evaluación para clasificadores (Priority: P2)

El lector quiere evaluar un clasificador: leer la matriz de confusión y elegir entre precisión, sensibilidad, especificidad, valores predictivos, F1 y Fβ según el costo de cada tipo de error.

**Why this priority**: Es el segmento donde el conocimiento se aplica directamente a modelos de IA, pero depende de los conceptos de probabilidad condicional de la historia 2.

**Independent Test**: Dada una matriz de confusión con VP = 40, FP = 10, FN = 5, VN = 45, el lector calcula precisión (0.80), tasa de aciertos (0.85), sensibilidad y especificidad, y decide si conviene priorizar sensibilidad o precisión en un caso de detección de enfermedad.

**Acceptance Scenarios**:

1. **Given** una matriz de confusión binaria, **When** el lector calcula la precisión, **Then** usa VP / (VP + FP) y distingue la Tasa de aciertos, (VP + VN) / (VP + FP + VN + FN), que sólo es informativa con clases balanceadas.
2. **Given** un escenario de detección de una enfermedad donde un falso negativo es grave, **When** el lector elige una métrica, **Then** justifica usar sensibilidad o Fβ con β > 1 en lugar de F1.
3. **Given** un problema multiclase con una matriz de confusión 4×4, **When** el lector calcula Macro F1 y Micro F1, **Then** explica que Micro F1 coincide con la Tasa de aciertos en clasificación multiclase de una sola etiqueta y que Macro F1 trata cada clase por igual, sin importar su tamaño.

---

### User Story 4 - Distribuciones de probabilidad (Priority: P2)

El lector quiere identificar qué distribución modela un fenómeno (binomial, normal, Poisson, uniforme continua o discreta, exponencial), leer su función de probabilidad o densidad y calcular un caso con Python.

**Why this priority**: Es el vocabulario para modelar datos, pero cada distribución es un bloque independiente que puede estudiarse por separado.

**Independent Test**: Dado un enunciado ("probabilidad de 4 de 10 artículos defectuosos con p = 0.1"; "llamadas por minuto con λ = 5"; "tiempo de espera uniforme entre 5 y 15 minutos"), el lector elige la distribución correcta y calcula la probabilidad o el valor esperado.

**Acceptance Scenarios**:

1. **Given** un número fijo de ensayos independientes con dos resultados posibles, **When** el lector busca la probabilidad de exactamente k éxitos, **Then** elige la distribución binomial con n y p y calcula P(X = k).
2. **Given** eventos raros con tasa promedio λ en un intervalo fijo, **When** el lector calcula P(X = k), **Then** usa la distribución de Poisson y verifica que E[X] = λ = Var[X].
3. **Given** el tiempo entre eventos sucesivos con tasa λ = 0.1 por minuto, **When** el lector calcula el valor esperado, **Then** obtiene 1/λ = 10 minutos y lo distingue de un conteo de eventos (Poisson).
4. **Given** la altura de una población con media 170 cm y desviación estándar 10 cm, **When** el lector aplica la regla empírica, **Then** concluye que aproximadamente 68% de los valores están entre 160 y 180 cm.

---

### User Story 5 - Medidas de información e inferencia estadística (Priority: P3)

El lector quiere entender entropía y entropía cruzada como medidas de incertidumbre y error de predicción, usar el Z-score para comparar datos y ejecutar una prueba de hipótesis (valor P y estadístico t) para decidir si la diferencia entre dos variantes, como un test A/B, es significativa.

**Why this priority**: Es la capa que conecta la teoría con la toma de decisiones y con la función de pérdida de modelos de clasificación. Puede estudiarse después de los fundamentos.

**Independent Test**: Con los datos del A/B test del apunte (1000 visitantes por diseño; 150 clics en A y 180 en B), el lector plantea H₀ y Hₐ, calcula el estadístico t con la fórmula agrupada del apunte (t ≈ −1.81) y el valor P bilateral con df = 999 (≈ 0.07), y decide que no rechaza H₀ con umbral 0.05.

**Acceptance Scenarios**:

1. **Given** una distribución uniforme sobre cuatro resultados, **When** el lector calcula la entropía, **Then** obtiene el máximo posible (2 bits) y explica que no hay una suposición mejor que otra.
2. **Given** una predicción Q y una distribución real P, **When** el lector calcula la entropía cruzada, **Then** explica por qué minimizarla acerca las predicciones a los datos reales.
3. **Given** un valor x = 85 con μ = 75 y σ = 5, **When** el lector calcula el Z-score, **Then** obtiene 2 y lo interpreta como dos desviaciones estándar por encima de la media.
4. **Given** los datos del A/B test, **When** el lector ejecuta la prueba, **Then** interpreta el valor P y concluye sobre la diferencia de tasas de clic con el umbral definido.

---

### User Story 6 - Ajuste a una distribución: test de bondad de ajuste y Q-Q plot (Priority: P3)

El lector quiere comprobar si una muestra sigue una distribución teórica (normal, exponencial, Poisson), leer un Q-Q plot y elegir entre un método gráfico y uno numérico (Kolmogorov-Smirnov, Anderson-Darling, Shapiro-Wilk).

**Why this priority**: Valida el supuesto de distribución que usan la prueba t y los modelos lineales. Depende de los conceptos de distribuciones de US4.

**Independent Test**: Con la columna "Height (cm)" de `heights_data.csv` y un Q-Q plot frente a la normal, el lector decide si las alturas son compatibles con la normal y justifica el método elegido.

**Acceptance Scenarios**:

1. **Given** una muestra y una distribución candidata, **When** el lector plantea la prueba, **Then** escribe H₀: X ~ F frente a H₁: X no ~ F y explica que un valor P bajo rechaza H₀.
2. **Given** un Q-Q plot de alturas frente a la normal, **When** el lector lo interpreta, **Then** concluye que los puntos cercanos a la recta indican compatibilidad con la normal y que las desviaciones en los extremos señalan colas distintas.
3. **Given** una muestra con colas pesadas, **When** el lector elige entre Kolmogorov-Smirnov, Anderson-Darling y Shapiro-Wilk, **Then** elige Anderson-Darling por su sensibilidad en las colas y Shapiro-Wilk sólo para normalidad.

---

### Edge Cases

- ¿Qué pasa cuando las clases están desbalanceadas? La Tasa de aciertos puede parecer alta aunque el modelo no detecte la clase minoritaria; el lector debe preferir sensibilidad, especificidad o F1/Fβ.
- ¿Qué pasa cuando P(B) = 0 en Bayes? La fórmula no está definida; el lector debe reconocer que el evento de evidencia no puede ocurrir.
- ¿Qué pasa cuando la varianza de una variable discreta uniforme se calcula con a y b mal ordenados? El resultado no tiene sentido; el lector debe verificar que a ≤ b.
- ¿Qué pasa cuando el valor P es exactamente igual al umbral? La regla de decisión debe declararse antes del experimento; el lector debe reportar el valor P y no cambiar el umbral después de ver los datos.
- ¿Qué pasa con la entropía de una distribución con un solo resultado posible? La entropía es 0; el lector debe interpretarlo como ausencia total de incertidumbre.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: El resumen MUST dividirse en segmentos que correspondan a las secciones del apunte (introducción e incertidumbre, conceptos fundamentales, reglas y Bayes, métricas de clasificación, distribuciones, medidas de información, inferencia), y cada segmento MUST poder leerse por separado.
- **FR-002**: Cada concepto MUST tener una definición corta en español, la fórmula con sus símbolos explicados y un ejemplo numérico tomado del apunte o construido con los mismos datos.
- **FR-003**: Cada segmento MUST indicar cuándo usar el concepto (caso de uso) y cuándo no usarlo.
- **FR-004**: El resumen MUST incluir un glosario de notación con cada símbolo de las fórmulas (por ejemplo E[X], Var(X), P(A|B), VP, FP, FN, VN, λ, μ, σ, H₀, Hₐ, Fβ) y su nombre en español, usando la terminología canónica de `GLOSSARY.md`.
- **FR-005**: El resumen MUST usar los términos canónicos de `GLOSSARY.md` y MUST NOT usar los términos listados en `_Evitar_` (por ejemplo "Accuracy" en lugar de "Precisión" en métricas, o "Recall" en lugar de "Sensibilidad").
- **FR-006**: Cada segmento MUST incluir al menos dos preguntas de validación, con la respuesta esperada y una explicación breve.
- **FR-007**: Las preguntas de validación MUST cubrir el cálculo (por ejemplo, obtener 0.167 en Bayes) y la elección de método (por ejemplo, cuándo usar Poisson en lugar de binomial).
- **FR-008**: El resumen MUST documentar las cuatro discrepancias del apunte: el doble significado de "precisión" (resuelto como Exactitud para calidad de datos y Precisión = VP / (VP + FP) para la métrica de clasificación), la etiqueta incorrecta de la especificidad como *False Negative Rate*, la fórmula general de la regla de la suma presentada como si fuera sólo para eventos mutuamente excluyentes, y la varianza del ejercicio de la aseguradora (la solución escrita da 98 019 900 €², el cálculo correcto es 99 000 000 €²).
- **FR-009**: El resumen MUST incluir una sección de Python por distribución, tomada del apunte, con la explicación de cada línea clave.
- **FR-010**: El resumen MUST incluir una sección de comprobación final con preguntas mixtas de todos los segmentos, con respuestas.
- **FR-011**: El resumen MUST incluir un segmento de ajuste a una distribución con H₀ y H₁, los tests Kolmogorov-Smirnov, Anderson-Darling y Shapiro-Wilk, y el Q-Q plot de alturas del notebook con explicación de cada línea clave de su código.

### Key Entities *(include if feature involves data)*

- **Segmento**: Una parte temática del resumen. Tiene título, prioridad, definición, fórmulas, ejemplos, casos de uso y preguntas de validación.
- **Concepto**: Un término del glosario canónico (por ejemplo Esperanza, Sensibilidad, Entropía). Tiene definición, símbolo y las condiciones en que se usa.
- **Fórmula**: Una expresión matemática asociada a un concepto, con la lista de símbolos que la componen.
- **Ejemplo**: Un caso numérico con datos y resultado esperado. Puede venir del apunte o construirse con los mismos datos.
- **Pregunta de validación**: Una pregunta con respuesta esperada, nivel (conocer, aplicar, elegir) y explicación.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Un lector que completa el resumen resuelve al menos 90% de las preguntas de validación de cada segmento sin consultar el apunte original.
- **SC-002**: El 100% de las fórmulas del resumen tiene su glosario de símbolos y coincide con la fórmula del apunte o con su forma corregida (especificidad, regla de la suma).
- **SC-003**: Cada uno de los cinco segmentos prioritarios puede leerse y validarse en menos de 30 minutos.
- **SC-004**: El 100% de los términos del resumen aparece en `GLOSSARY.md` con su forma canónica y ninguno aparece en su forma `_Evitar_`.
- **SC-005**: Un revisor puede identificar, para cada caso de uso, qué distribución o métrica aplicar, verificando que la elección coincida con la respuesta esperada de la pregunta de validación.

## Assumptions

- El apunte de OBS Business School (Moisés Cantón Jara) es la única fuente. Los ejemplos que no aparecen en el apunte se construyen con sus mismos datos (por ejemplo, el dado y la matriz de confusión de ejemplo).
- El lector tiene conocimientos básicos de álgebra y de notación de sumatorias. No se asume experiencia previa en estadística.
- Las discrepancias del apunte se resuelven como quedó registrado en `GLOSSARY.md`: "Exactitud" para calidad de datos, "Precisión" = VP / (VP + FP) para la métrica (según la clarificación del 2026-11-26), fórmula de especificidad VN / (VN + FP) y fórmula general de la regla de la suma.
- El test A/B usa la fórmula agrupada de tasas de conversión del apunte, con df = min(n) − 1 y valor P bilateral, tal como se fijó en la sesión de clarificación del 2026-11-26.
- Los fragmentos de Python se presentan como referencia del apunte; no se evalúan ni se ejecutan como parte de la especificación.
- Las preguntas de validación tienen respuesta única y se redactan en español.
- No se incluye el análisis de datos reales ni la implementación de los modelos de IA que usan estos conceptos.
