# Quickstart: validar el resumen de probabilidad y estadística

Guía para comprobar que el resumen terminado cumple la spec. No describe la implementación: eso vive en `tasks.md`.

## Prerequisitos

- Repo clonado en la rama `001-probabilidad-estadistica-resumen`.
- Python 3 para la verificación de cifras (opcional, con `scipy` en el venv `./.venv/`).
- Visor Markdown con soporte de LaTeX (Obsidian o equivalente).

## Paso 1: Lectura por segmento (SC-003)

1. Abrir `probabilidad-estadistica/resumen/00-leeme.md` y seguir el orden indicado.
2. Leer cada segmento `01` a `05b` por separado. Cada uno debe tener definición, fórmula con símbolos, ejemplo, casos de uso y al menos dos preguntas.
3. Cronometrar: cada segmento debe leerse y validarse en menos de 30 minutos.

**Esperado**: un lector sin experiencia previa completa cada segmento dentro del tiempo.

## Paso 2: Cifras de referencia

Verificar que el resumen contiene estos valores (ver `research.md`):

| Caso | Valor esperado |
|------|----------------|
| E[X] de un dado justo | 3.5 |
| Bayes: P(Cáncer \| Fumador) | ≈ 0.167 |
| Precisión = VP/(VP+FP) con VP=40, FP=10 | 0.80 |
| Tasa de aciertos con VP=40, FP=10, FN=5, VN=45 | 0.85 |
| Varianza del pago de la aseguradora (p=0.01, 100 000 €) | 99 000 000 €² (no 98 019 900 €²) |
| Sensibilidad con los mismos datos | 40/45 ≈ 0.889 |
| Especificidad con los mismos datos | 45/55 ≈ 0.818 |
| Entropía uniforme en 4 resultados | 2 bits |
| Z-score (x=85, μ=75, σ=5) | 2 |
| Tiempo esperado con λ = 0.1 | 10 minutos |
| Test A/B: estadístico t | ≈ −1.81 |
| Test A/B: valor P bilateral (df = 999) | ≈ 0.07 |

**Esperado**: cada cifra aparece con el valor indicado y con la decisión correcta cuando aplica (en A/B, no se rechaza H₀ con umbral 0.05).

## Paso 3: Terminología

1. Buscar en el resumen los términos de `_Evitar_` de `GLOSSARY.md` (p. ej. "Accuracy", "Recall", "Gaussiana", "Suceso", "p-value", "Valor esperado" cuando se refiere a la variable).
2. Confirmar que las formas canónicas aparecen: Precisión, Sensibilidad, Distribución normal, Evento, Valor P.

**Esperado**: ningún término de `_Evitar_` aparece fuera de notas que lo citen explícitamente (SC-004).

## Paso 4: Discrepancias y glosario de notación

1. Abrir `07-discrepancias.md` y confirmar que documenta las cuatro discrepancias de FR-008.
2. Abrir `06-glosario-notacion.md` y confirmar que cada símbolo de las fórmulas (E[X], Var(X), P(A|B), VP, FP, FN, VN, λ, μ, σ, H₀, Hₐ, Fβ) tiene nombre en español.

**Esperado**: ambos archivos completos (FR-004, FR-008).

## Paso 5: Comprobación final

1. Resolver `08-comprobacion-final.md` sin consultar los segmentos.
2. Comparar con las respuestas.

**Esperado**: al menos 90% de aciertos (SC-001).

## Criterio de éxito

Todos los pasos pasan. Si un paso falla, la corrección va al segmento correspondiente y se vuelve a validar desde el paso 1.
