## Macro F1 y Micro F1

Para problemas con más de dos clases, se calcula el [[resumen/glosario/27-f1-score|F1]] de cada clase y luego se agregan.

- **[[resumen/glosario/28-macro-f1-score|Macro F1 Score]]**: promedio simple de los [[resumen/glosario/27-f1-score|F1]] de cada clase. Cada clase pesa igual, sin importar su tamaño.
- **[[resumen/glosario/29-micro-f1-score|Micro F1 Score]]**: se suman [[resumen/glosario/23-verdadero-positivo|VP]], [[resumen/glosario/24-falso-positivo|FP]] y [[resumen/glosario/25-falso-negativo|FN]] de todas las clases y luego se calcula el [[resumen/glosario/27-f1-score|F1]]. En clasificación multiclase de una sola etiqueta coincide con la [[resumen/glosario/17-tasa-de-aciertos|tasa de aciertos]].

**Caso de referencia 4×4** (construido). Filas: clase real. Columnas: clase predicha.

|       | A  | B  | C  | D  | Total |
|-------|----|----|----|----|-------|
| **A** | 20 | 2  | 1  | 1  | 24    |
| **B** | 3  | 15 | 2  | 0  | 20    |
| **C** | 1  | 4  | 10 | 5  | 20    |
| **D** | 0  | 1  | 2  | 13 | 16    |

- [[resumen/glosario/27-f1-score|F1]] por clase: A = 0.833, B = 0.714, C = 0.571, D = 0.743.
- **[[resumen/glosario/28-macro-f1-score|Macro F1]]** = $(0.833 + 0.714 + 0.571 + 0.743) / 4 \approx 0.715$.
- **[[resumen/glosario/29-micro-f1-score|Micro F1]]** = $\frac{2 \cdot 58}{2 \cdot 58 + 22 + 22} = 0.725$.
- [[resumen/glosario/17-tasa-de-aciertos|Tasa de aciertos]] = $58 / 80 = 0.725$. Coincide con el [[resumen/glosario/29-micro-f1-score|Micro F1]].

Interpretación: el [[resumen/glosario/28-macro-f1-score|Macro F1]] penaliza la clase C, la peor, con el mismo peso que las demás. El [[resumen/glosario/29-micro-f1-score|Micro F1]] está dominado por las clases grandes, como A.

**Cuándo usar [[resumen/glosario/28-macro-f1-score|Macro F1]].** Cuando todas las clases importan por igual, aunque alguna sea pequeña.

**Cuándo usar [[resumen/glosario/29-micro-f1-score|Micro F1]].** Cuando importa el rendimiento global sobre todos los casos.
