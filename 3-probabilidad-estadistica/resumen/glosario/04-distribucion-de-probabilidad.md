---
aliases: ["Distribución de probabilidad"]
categoria: "Probabilidad"
---
# Distribución de probabilidad

**Categoría:** Probabilidad

## Definición

Descripción de los valores que puede tomar una [[resumen/glosario/03-variable-aleatoria|variable aleatoria]] y de la probabilidad asociada a cada uno.

## Fórmula

$$
P(X = k) \quad \text{(discreta)} \qquad\qquad P(a \le X \le b) = \int_a^b f(x)\,dx \quad \text{(continua)}
$$

Símbolos:

- $P(X = k)$: probabilidad de que $X$ tome el valor $k$ (función de masa).
- $f(x)$: densidad de una variable continua. La probabilidad de un intervalo es el área bajo $f$.

## Cómo se lee

Las distribuciones discretas asignan probabilidad a valores aislados. Las continuas usan una densidad, y la probabilidad de un valor exacto es cero: sólo tienen probabilidad los intervalos.

## Ejemplo

Un dado justo: $P(X = x) = 1/6$ para cada cara. Es una [[resumen/glosario/35-distribucion-uniforme-discreta|distribución uniforme discreta]].

## Cuándo usar

Para describir completamente una [[resumen/glosario/03-variable-aleatoria|variable aleatoria]]. Elige la distribución según lo que se cuenta o se mide: ensayos con éxito o fracaso, conteos de [[resumen/glosario/09-evento|eventos]] raros, tiempos de espera, magnitudes simétricas.

## Cuándo no usar

Para resumir una variable en un solo número. Para eso se usan la [[resumen/glosario/05-esperanza|esperanza]] y la [[resumen/glosario/06-varianza|varianza]].

## Ver también

- [[resumen/glosario/31-distribucion-binomial|Distribución binomial]]
- [[resumen/glosario/32-distribucion-normal|Distribución normal]]
- [[resumen/glosario/33-distribucion-de-poisson|Distribución de Poisson]]
- [[resumen/glosario/34-distribucion-uniforme-continua|Distribución uniforme continua]]
- [[resumen/glosario/35-distribucion-uniforme-discreta|Distribución uniforme discreta]]
- [[resumen/glosario/36-distribucion-exponencial|Distribución exponencial]]

## Aparece en

- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
