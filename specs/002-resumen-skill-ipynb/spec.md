# Feature Specification: Skill de resumen en notebooks para probabilidad y estadística

**Feature Branch**: `002-resumen-skill-ipynb`

**Created**: 2026-12-03

**Status**: Draft

**Input**: User description: "Definir una skill de resumen que sepa usar Python, pandas, ipynb, la skill /qna-ipynb y una terminología clara, considerando el glosario (GLOSSARY.md) y explicaciones de cómo leer fórmulas, nombres de variables, etc."

## Clarifications

### Session 2026-12-03

- Q: ¿Dónde se guarda el notebook de resumen generado: junto al resumen Markdown del tema, en `practicas/` o en una carpeta nueva? → A: Junto al resumen Markdown del tema, en `3-probabilidad-estadistica/resumen/<tema>/`.
- Q: ¿Qué pasa si ya existe el notebook del tema al regenerarlo: sobrescribir sin preguntar, preguntar antes o guardar una copia? → A: Preguntar antes de sobrescribir; no se reemplaza ningún notebook existente sin confirmación del lector.
- Q: ¿Qué tan cerca debe estar un valor calculado del valor de referencia del apunte para considerarlo correcto? → A: Diferencia relativa de hasta 1%.
- Q: ¿La skill se ejecuta sólo con su comando de barra, o también cuando el lector pide en lenguaje natural un resumen de un tema? → A: Sólo con su comando de barra (invocada por el usuario).

## Contexto y público

El repositorio ya contiene un resumen en Markdown del curso "Probabilidad y Estadística en IA" (`3-probabilidad-estadistica/resumen/`) y un vocabulario canónico en `GLOSSARY.md`. Esta feature define una skill que produce **resúmenes ejecutables en Jupyter Notebook (.ipynb)** de un tema del curso: explica el concepto, lee cada fórmula símbolo por símbolo, usa Python con pandas para el cálculo y remite a `/qna-ipynb` cuando el lector necesita una práctica resuelta y verificada.

El público es un estudiante o profesional que se inicia en IA y necesita leer el lenguaje matemático de la probabilidad y la estadística sin ambigüedad.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Resumen ejecutable de un tema (Priority: P1)

Un lector pide un resumen de un tema del curso (por ejemplo, "Regla de Bayes") y recibe un notebook que explica el concepto, muestra la fórmula, lee cada símbolo con su nombre canónico y calcula un ejemplo con Python y pandas.

**Why this priority**: Es el resultado principal de la skill. Sin él no hay nada que validar.

**Independent Test**: Pedir la skill para un único tema y verificar que el notebook resultante se ejecuta de principio a fin sin errores y contiene concepto, fórmula, lectura de símbolos y un cálculo.

**Acceptance Scenarios**:

1. **Given** un tema existente del resumen, **When** el lector invoca la skill con ese tema, **Then** se genera un `.ipynb` con las secciones: definición, fórmula, lectura de símbolos, ejemplo en Python con pandas y resumen final.
2. **Given** el notebook generado, **When** se ejecutan todas sus celdas en orden, **Then** no hay errores y los resultados numéricos coinciden con los del resumen Markdown del tema.
3. **Given** una fórmula en el notebook, **When** el lector mira sus símbolos, **Then** cada variable aparece con su nombre canónico de `GLOSSARY.md` (por ejemplo, "Probabilidad a priori", "Verdadero positivo (VP)") y no con un término listado en `_Evitar_`.

---

### User Story 2 - Lectura de fórmulas y nombres de variables (Priority: P1)

El lector quiere saber qué significa cada símbolo de una fórmula (P(A|B), E[X], λ, σ, μ, H₀) y cuándo usarla. La skill incluye una tabla de lectura por fórmula: nombre en español, significado en palabras y el código Python equivalente.

**Why this priority**: Es el objetivo explícito de la petición ("explicaciones de cómo leer fórmulas, nombres de variables"). Sin esta lectura, el notebook no cumple su propósito.

**Independent Test**: Dada la fórmula de Bayes, el lector identifica sin consultar el resumen que P(A) es la probabilidad a priori, P(B|A) es la verosimilitud y P(B) es la probabilidad marginal.

**Acceptance Scenarios**:

1. **Given** una fórmula con varios símbolos, **When** se genera la sección de lectura, **Then** cada símbolo tiene una fila con: símbolo, nombre canónico, significado en palabras y su equivalente en Python.
2. **Given** un símbolo que el glosario define con dos nombres (por ejemplo, Sensibilidad y Recall), **When** se escribe la lectura, **Then** se usa sólo el nombre canónico y el alias se menciona únicamente como "Evitar" para que el lector lo reconozca al leer otras fuentes.
3. **Given** una notación con etiqueta incorrecta en los apuntes (por ejemplo, Especificidad rotulada como False Negative Rate), **When** se explica la fórmula, **Then** se usa la fórmula canónica de `GLOSSARY.md` y se señala la discrepancia en una nota.

---

### User Story 3 - Cálculo reproducible con pandas (Priority: P2)

El lector quiere que los ejemplos numéricos sean reproducibles. Los cálculos usan pandas (DataFrames para tablas y matrices de confusión, Series para distribuciones) y el resultado se compara con un valor de referencia.

**Why this priority**: Da confianza en el resumen y conecta la teoría con el trabajo real con datos, pero depende de US1.

**Independent Test**: Con la matriz de confusión VP = 40, FP = 10, FN = 5, VN = 45, el notebook calcula con pandas una precisión de 0.80 y una tasa de aciertos de 0.85, y hace una aserción que falla si el valor cambia.

**Acceptance Scenarios**:

1. **Given** un ejemplo con tabla de datos, **When** se ejecuta la celda de pandas, **Then** se muestra un DataFrame legible con los nombres de columna canónicos.
2. **Given** un cálculo con valor de referencia del apunte, **When** se ejecuta el notebook, **Then** una celda compara el resultado con el valor de referencia y muestra si coinciden dentro de una tolerancia explícita.

---

### User Story 4 - Integración con /qna-ipynb para practicar (Priority: P2)

Al terminar el resumen, la skill ofrece al lector una o más preguntas de validación y, si el lector las pide, delega la resolución completa a `/qna-ipynb`, que genera un notebook de práctica bajo `3-probabilidad-estadistica/practicas/`.

**Why this priority**: Conecta el resumen con la práctica verificada, pero el resumen debe funcionar sin ella.

**Independent Test**: Tras generar el resumen de un tema, la skill propone una pregunta de validación y, al pedirla, invoca `/qna-ipynb` con el tema y el glosario como contexto.

**Acceptance Scenarios**:

1. **Given** un resumen completado, **When** termina la generación, **Then** incluye al menos una pregunta de validación con su respuesta oculta o en una celda separada.
2. **Given** que el lector pide resolver una pregunta, **When** la skill delega, **Then** llama a `/qna-ipynb` con la pregunta y no duplica su lógica de verificación.

---

### User Story 5 - Terminología coherente con el glosario (Priority: P3)

Antes de escribir, la skill lee `GLOSSARY.md` y usa sus términos canónicos en todo el texto del notebook. Si encuentra un término que el glosario no define, lo señala al lector en lugar de inventar un nombre.

**Why this priority**: Garantiza consistencia con el resto del repositorio. Es importante, pero el resumen puede generarse sin ella en un primer uso.

**Independent Test**: Se genera un resumen y se buscan en el texto los términos de `_Evitar_`; no debe aparecer ninguno fuera de una nota explícita.

**Acceptance Scenarios**:

1. **Given** el glosario, **When** se genera el texto, **Then** no aparece ningún término listado en `_Evitar_` salvo dentro de una nota que lo menciona como alias.
2. **Given** un concepto del tema que no está en el glosario, **When** la skill lo usa, **Then** lo marca como "término pendiente de glosario" para que se agregue con `domain-modeling`, en lugar de definirlo en el notebook.

---

### Edge Cases

- ¿Qué pasa cuando el tema pedido no existe en `3-probabilidad-estadistica/resumen/`? La skill se detiene y lista los temas disponibles.
- ¿Qué pasa cuando una celda de Python falla al ejecutarse? El notebook no se entrega como correcto; la skill reporta la celda y el error.
- ¿Qué pasa cuando el apunte y el glosario discrepan (por ejemplo, la etiqueta de la Especificidad)? Se usa el glosario y se deja una nota con la discrepancia.
- ¿Qué pasa si una fórmula usa un símbolo que no aparece en el glosario? Se lista como término pendiente y no se inventa su definición.
- ¿Qué pasa con las notaciones de Python para estadísticos (por ejemplo, `scipy.stats`)? Se permite usar scipy sólo para comparaciones de referencia; el cálculo principal usa pandas y NumPy.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: La skill MUST producir un archivo `.ipynb` como salida principal del resumen de un tema, guardado en `3-probabilidad-estadistica/resumen/<tema>/`, junto al resumen Markdown del tema.
- **FR-002**: La skill MUST usar Python como lenguaje de los ejemplos y pandas para las tablas, DataFrames y Series.
- **FR-003**: La skill MUST leer `GLOSSARY.md` antes de escribir y usar sólo sus términos canónicos.
- **FR-004**: La skill MUST NOT usar en el texto ningún término listado en `_Evitar_`, salvo en una nota que lo nombra como alias.
- **FR-005**: Cada fórmula del notebook MUST incluir una tabla de lectura con: símbolo, nombre canónico, significado en palabras y equivalente en Python.
- **FR-006**: La skill MUST incluir una sección que explique cuándo usar cada fórmula o distribución, no sólo cómo calcularla.
- **FR-007**: Cada cálculo con valor de referencia MUST compararse con ese valor en una celda, con una diferencia relativa de hasta 1% como tolerancia explícita.
- **FR-008**: El notebook MUST ejecutarse de principio a fin sin errores antes de entregarse.
- **FR-009**: La skill MUST incluir al menos una pregunta de validación al final del resumen.
- **FR-010**: Cuando el lector pida resolver una pregunta, la skill MUST delegar la resolución completa a `/qna-ipynb` y no reimplementarla.
- **FR-011**: La skill MUST señalar, con una nota, cada discrepancia entre el apunte y `GLOSSARY.md`, y usar la fórmula canónica.
- **FR-012**: La skill MUST marcar como "término pendiente de glosario" cualquier concepto que no esté en `GLOSSARY.md`, sin crear su definición en el notebook.
- **FR-013**: La skill MUST NOT editar `GLOSSARY.md` ni `GLOSSARY-MAP.md`; los cambios al glosario pasan por `domain-modeling`.
- **FR-014**: La skill MUST NOT escribir en `specs/` ni en `.specify/`.
- **FR-015**: Si ya existe un notebook de resumen para el tema, la skill MUST preguntar al lector antes de sobrescribirlo y MUST NOT reemplazarlo sin confirmación.
- **FR-016**: La skill MUST ejecutarse sólo cuando el lector invoca su comando de barra; no se activa por peticiones en lenguaje natural.

### Key Entities *(include if feature involves data)*

- **Tema**: Un segmento del resumen en `3-probabilidad-estadistica/resumen/` (por ejemplo, "Reglas y Bayes"). Tiene una o más fórmulas y, opcionalmente, un dataset de referencia.
- **Fórmula leída**: Una fórmula junto con su tabla de símbolos, nombres canónicos, significado y equivalente en Python.
- **Término canónico**: Entrada de `GLOSSARY.md` con su nombre preferido, definición y lista de `_Evitar_`.
- **Pregunta de validación**: Pregunta corta, con respuesta esperada, que el lector puede resolver o delegar a `/qna-ipynb`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Para cualquier tema del resumen, el notebook generado se ejecuta completo sin errores en la primera ejecución limpia (100% de los temas probados).
- **SC-002**: En cada notebook generado, el 100% de los símbolos de fórmula aparecen en una tabla de lectura con nombre canónico.
- **SC-003**: Ningún término de `_Evitar_` aparece en el texto del notebook fuera de una nota explícita (0 apariciones no justificadas).
- **SC-004**: Los valores numéricos del notebook coinciden con los valores de referencia del resumen dentro de la tolerancia declarada (100% de los casos con referencia).
- **SC-005**: Un lector sin experiencia previa identifica correctamente la función de cada símbolo de la fórmula de Bayes sin consultar otra fuente (lo verifica un revisor humano en al menos 3 de 3 símbolos).
- **SC-006**: Al pedir una pregunta de validación resuelta, el lector recibe un notebook de práctica generado por `/qna-ipynb` en menos de un intento adicional.

## Assumptions

- La salida principal es un notebook `.ipynb` por tema, guardado en `3-probabilidad-estadistica/resumen/<tema>/` (decidido en la clarificación de la sesión 2026-12-03).
- "Python, pandas, ipynb" son restricciones explícitas del usuario, no decisiones de implementación abiertas; por eso aparecen en los requisitos.
- `/qna-ipynb` ya existe y genera notebooks de práctica bajo `3-probabilidad-estadistica/practicas/`; esta feature sólo lo invoca.
- El glosario canónico es `GLOSSARY.md` en la raíz; no hay `GLOSSARY-MAP.md` ni contextos separados.
- Los temas válidos son los de `3-probabilidad-estadistica/resumen/`.
- La skill se define en `skills/<nombre>/` del plugin `harness`, según la convención de `CLAUDE.md`.
- Los datos de referencia (por ejemplo, `heights_data.csv`) ya están en `3-probabilidad-estadistica/assets/`.
