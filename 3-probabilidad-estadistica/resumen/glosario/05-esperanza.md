---
aliases: ["Esperanza"]
categoria: "Probabilidad"
---
# Esperanza

**Categoría:** Probabilidad · **Símbolo:** $\mathbb{E}[X]$

## Definición

Valor promedio que se espera de una [[resumen/glosario/03-variable-aleatoria|variable aleatoria]] en un conjunto de resultados posibles, ponderado por sus probabilidades.

## Fórmula

$$
\mathbb{E}[X] = \sum_x x \cdot P(X = x)
$$

Símbolos:

- $\mathbb{E}[X]$: esperanza de la variable $X$.
- $x$: cada valor que puede tomar $X$.
- $P(X = x)$: probabilidad de que $X$ tome el valor $x$.

## Cómo se lee

Multiplica cada valor posible por su probabilidad y suma. Es una media ponderada: los valores probables pesan más.

## Ejemplo

- Dado justo: $\mathbb{E}[X] = \frac{1}{6}(1 + 2 + \dots + 6) = 3.5$. No es una cara posible: es el promedio a largo plazo.
- Aseguradora: $\mathbb{E}[X] = 0.01 \cdot 100\,000 + 0.99 \cdot 0 = 1\,000$ €.

## Cuándo usar

Para predecir el promedio a largo plazo de una magnitud aleatoria.

## Cuándo no usar

Para predecir un resultado concreto: la esperanza puede no ser un valor que la variable tome nunca.

## Ver también

- [[resumen/glosario/03-variable-aleatoria|Variable aleatoria]]
- [[resumen/glosario/06-varianza|Varianza]]
- [[resumen/glosario/07-desviacion-estandar|Desviación estándar]]
- [[resumen/glosario/08-covarianza|Covarianza]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/01-fundamentos/01-fundamentos|01 Fundamentos]]
- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
- [[resumen/05-informacion-inferencia/05-informacion-inferencia|05 Información e inferencia]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
