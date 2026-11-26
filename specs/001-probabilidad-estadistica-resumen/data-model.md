# Data Model: Resumen segmentado de probabilidad y estadística para IA

Entidades de la spec (Key Entities) llevadas a la estructura de archivos. No hay base de datos: el "modelo" describe lo que cada archivo debe contener.

## Segmento

Un archivo `probabilidad-estadistica/resumen/NN-<slug>.md`.

| Campo | Regla |
|-------|-------|
| `titulo` | Encabezado H1 con el nombre de la historia (p. ej. "Fundamentos: incertidumbre, esperanza, varianza y covarianza") |
| `prioridad` | P1, P2 o P3, en el encabezado o en la primera línea |
| `conceptos` | Lista de conceptos del glosario que cubre; cada uno aparece con su nombre canónico |
| `casos_de_uso` | Sección con "cuándo usar" y "cuándo no usar" (FR-003) |
| `preguntas` | Entre 2 y 5, ver Pregunta de validación |

## Concepto

Entrada de `GLOSSARY.md`. Cada concepto aparece en un segmento y en el glosario de notación si tiene símbolo.

| Campo | Regla |
|-------|-------|
| `nombre` | Forma canónica de `GLOSSARY.md`; nunca una forma de `_Evitar_` |
| `definicion` | Una o dos frases en español |
| `simbolo` | Opcional; p. ej. E[X], Var(X), VP, λ |
| `uso` | Condiciones de uso y de no uso |

## Fórmula

| Campo | Regla |
|-------|-------|
| `expresion` | En LaTeX inline |
| `simbolos` | Lista de cada símbolo con su nombre en español (FR-002) |
| `lectura` | La fórmula leída en palabras |

## Ejemplo

| Campo | Regla |
|-------|-------|
| `datos` | Del apunte o construido con sus mismos datos (Assumptions) |
| `resultado` | Valor esperado redondeado de forma explícita (p. ej. 0.167, 3.5, 2 bits, t ≈ −1.81) |
| `origen` | "apunte" o "construido" |

## Pregunta de validación

| Campo | Regla |
|-------|-------|
| `enunciado` | Pregunta con respuesta única |
| `nivel` | conocer, aplicar o elegir |
| `respuesta` | Valor o elección esperada |
| `explicacion` | Breve; por qué esa respuesta |

## Relaciones

- Un segmento cubre varios conceptos; un concepto puede aparecer en más de un segmento, pero su definición canónica vive en el glosario de notación (`06-glosario-notacion.md`).
- Una fórmula pertenece a un concepto; un ejemplo ilustra una fórmula.
- Una pregunta de validación pertenece a un segmento; la comprobación final (`08-comprobacion-final.md`) reúne preguntas de todos los segmentos.
