---
aliases: ["Coeficiente de correlación de Pearson (r)"]
categoria: "Modelos de machine learning"
---
# Coeficiente de correlación de Pearson (r)

**Categoría:** Modelos de machine learning

## Definición

Covarianza normalizada por las desviaciones estándar de ambas variables. r = 1 o −1 indica relación lineal perfecta; r = 0 indica ausencia de relación lineal.

## Fórmula

$$
r = \frac{\sum_i (x_i - \bar x)(y_i - \bar y)}{\sqrt{\sum_i (x_i - \bar x)^2}\,\sqrt{\sum_i (y_i - \bar y)^2}}
$$

## Cómo se lee

La covarianza de $x$ e $y$ dividida por el producto de sus desviaciones estándar. Va de $-1$ a $1$.

## Ejemplo

En `insurance.csv`, `smoker` correlaciona con el coste del seguro con $r \approx 0.79$.

## Cuándo usar

Para medir relaciones lineales, construir la matriz de correlación y detectar multicolinealidad.

## Cuándo no usar

Relaciones curvas (usa Spearman o Kendall), datos con valores atípicos o para concluir causalidad.

## Ver también

- [[resumen/glosario/04-regresion-lineal|Regresión lineal]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/01-regresion-lineal/01-regresion-lineal|01 Regresión lineal]]
- [[resumen/08-glosario-notacion/08-glosario-notacion|08 Glosario de notación]]
