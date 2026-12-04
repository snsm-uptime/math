---
aliases: ["Valor predictivo negativo", "VPN"]
categoria: "Clasificación"
---
# Valor predictivo negativo

**Categoría:** Clasificación

## Definición

Proporción de [[resumen/glosario/26-verdadero-negativo|verdaderos negativos]] entre todas las predicciones negativas: [[resumen/glosario/26-verdadero-negativo|VN]] / ([[resumen/glosario/26-verdadero-negativo|VN]] + [[resumen/glosario/25-falso-negativo|FN]]).

## Fórmula

$$
\text{VPN} = \frac{VN}{VN + FN}
$$

## Cómo se lee

Si el modelo dice "negativo", ¿cuánto me creo ese resultado?

## Ejemplo

Con [[resumen/glosario/26-verdadero-negativo|VN]] = 45 y [[resumen/glosario/25-falso-negativo|FN]] = 5: $\frac{45}{50} = 0.90$.

## Cuándo usar

Para saber qué tan fiable es una predicción negativa concreta.

## Ver también

- [[resumen/glosario/20-valor-predictivo-positivo|Valor predictivo positivo]]
- [[resumen/glosario/19-especificidad|Especificidad]]

## Aparece en

- [[resumen/03-metricas-clasificacion/03-metricas-clasificacion|03 Métricas de clasificación]]
