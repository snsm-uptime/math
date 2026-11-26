## Matriz de confusión

**Definición.** Tabla que cruza las predicciones de un clasificador con las clases reales.

|                   | Predicho positivo | Predicho negativo |
|-------------------|-------------------|-------------------|
| **Real positivo** | [[resumen/glosario/23-verdadero-positivo\|VP]]                | [[resumen/glosario/25-falso-negativo\|FN]]                |
| **Real negativo** | [[resumen/glosario/24-falso-positivo\|FP]]                | [[resumen/glosario/26-verdadero-negativo\|VN]]                |

- **[[resumen/glosario/23-verdadero-positivo|VP]]** ([[resumen/glosario/23-verdadero-positivo|verdadero positivo]]): positivo real que el modelo predice como positivo.
- **[[resumen/glosario/24-falso-positivo|FP]]** ([[resumen/glosario/24-falso-positivo|falso positivo]]): negativo real que el modelo predice como positivo.
- **[[resumen/glosario/26-verdadero-negativo|VN]]** ([[resumen/glosario/26-verdadero-negativo|verdadero negativo]]): negativo real que el modelo predice como negativo.
- **[[resumen/glosario/25-falso-negativo|FN]]** ([[resumen/glosario/25-falso-negativo|falso negativo]]): positivo real que el modelo predice como negativo.

**Caso de referencia.** [[resumen/glosario/23-verdadero-positivo|VP]] = 40, [[resumen/glosario/24-falso-positivo|FP]] = 10, [[resumen/glosario/25-falso-negativo|FN]] = 5, [[resumen/glosario/26-verdadero-negativo|VN]] = 45 (construido). Total = 100.
