## 2. Etiqueta incorrecta de la especificidad

**En el apunte.** La [[resumen/glosario/19-especificidad|especificidad]] [[resumen/glosario/26-verdadero-negativo|VN]] / ([[resumen/glosario/26-verdadero-negativo|VN]] + [[resumen/glosario/24-falso-positivo|FP]]) aparece etiquetada como *False Negative Rate*.

**Por qué es incorrecto.** La tasa de [[resumen/glosario/25-falso-negativo|falsos negativos]] es [[resumen/glosario/25-falso-negativo|FN]] / ([[resumen/glosario/25-falso-negativo|FN]] + [[resumen/glosario/23-verdadero-positivo|VP]]) = 1 − [[resumen/glosario/18-sensibilidad|Sensibilidad]]. Es otra métrica distinta.

**Resolución en el resumen.** La fórmula [[resumen/glosario/26-verdadero-negativo|VN]] / ([[resumen/glosario/26-verdadero-negativo|VN]] + [[resumen/glosario/24-falso-positivo|FP]]) se llama **[[resumen/glosario/19-especificidad|Especificidad]]**, que es lo que mide. Es igual a 1 − FPR. Ver [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]].

**Ejemplo para verlo.** Con [[resumen/glosario/23-verdadero-positivo|VP]] = 40, [[resumen/glosario/24-falso-positivo|FP]] = 10, [[resumen/glosario/25-falso-negativo|FN]] = 5 y [[resumen/glosario/26-verdadero-negativo|VN]] = 45:

- [[resumen/glosario/19-especificidad|Especificidad]] = 45 / 55 ≈ 0.818.
- Tasa de [[resumen/glosario/25-falso-negativo|falsos negativos]] = 5 / 45 ≈ 0.111 = 1 − 0.889 ([[resumen/glosario/18-sensibilidad|sensibilidad]]).

Son números distintos y significados distintos.
