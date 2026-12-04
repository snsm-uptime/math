---
aliases: ["Varianza"]
categoria: "Probabilidad"
---
# Varianza

**Categoría:** Probabilidad · **Símbolo:** $\operatorname{Var}(X)$

## Definición

Medida de cuánto se dispersan los valores de una [[resumen/glosario/03-variable-aleatoria|variable aleatoria]] alrededor de su [[resumen/glosario/05-esperanza|esperanza]].

## Fórmula

$$
\operatorname{Var}(X) = \mathbb{E}\bigl[(X - \mathbb{E}[X])^2\bigr]
$$

Símbolos:

- $\operatorname{Var}(X)$: varianza de $X$.
- $\mathbb{E}[X]$: [[resumen/glosario/05-esperanza|esperanza]] de $X$.
- $(X - \mathbb{E}[X])^2$: desviación al cuadrado de cada valor.

## Cómo se lee

Resta a cada valor la [[resumen/glosario/05-esperanza|esperanza]], eleva al cuadrado y promedia. Elevar al cuadrado quita el signo y penaliza más los valores alejados. Por eso queda en unidades al cuadrado (euros², cm²…).

## Ejemplo

- Dado justo: $\operatorname{Var}(X) = 35/12 \approx 2.917$.
- Aseguradora: $\operatorname{Var}(X) = 99\,000\,000$ €². El apunte escribe 98 019 900 €², que es un error de cálculo.

## Cuándo usar

Para comparar la dispersión de dos variables con la misma [[resumen/glosario/05-esperanza|esperanza]], o para cuantificar el riesgo.

## Cuándo no usar

Cuando necesitas la dispersión en las mismas unidades que los datos: usa la [[resumen/glosario/07-desviacion-estandar|desviación estándar]].

## Ver también

- [[resumen/glosario/05-esperanza|Esperanza]]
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
