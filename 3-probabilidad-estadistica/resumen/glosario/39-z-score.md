---
aliases: ["Z-score"]
categoria: "Inferencia"
---
# Z-score

**Categoría:** Inferencia · **Símbolo:** $z$

## Definición

Número de [[resumen/glosario/07-desviacion-estandar|desviaciones estándar]] que un valor $x$ se aleja de la media $\mu$.

## Fórmula

$$
z = \frac{x - \mu}{\sigma}
$$

Símbolos:

- $x$: valor que se evalúa.
- $\mu$: media ([[resumen/glosario/05-esperanza|esperanza]] de la distribución).
- $\sigma$: [[resumen/glosario/07-desviacion-estandar|desviación estándar]].

## Cómo se lee

Un $z$ positivo indica que el valor está por encima de la media y uno negativo, por debajo. Cuanto mayor su valor absoluto, más lejos está.

## Ejemplo

Con $x = 85$, $\mu = 75$ y $\sigma = 5$: $z = 2$, dos [[resumen/glosario/07-desviacion-estandar|desviaciones estándar]] por encima de la media. En una [[resumen/glosario/32-distribucion-normal|distribución normal]], $|z| > 2$ ya es inusual.

## Cuándo usar

Para comparar magnitudes con escalas distintas, detectar valores atípicos o preprocesar variables antes de entrenar modelos sensibles a la escala.

## Cuándo no usar

Para corregir una distribución muy asimétrica: sólo centra y escala.

## Ver también

- [[resumen/glosario/32-distribucion-normal|Distribución normal]]
- [[resumen/glosario/07-desviacion-estandar|Desviación estándar]]
- [[resumen/glosario/05-esperanza|Esperanza]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/05-informacion-inferencia/05-informacion-inferencia|05 Información e inferencia]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
