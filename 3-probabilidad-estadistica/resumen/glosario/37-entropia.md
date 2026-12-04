---
aliases: ["Entropía"]
categoria: "Información"
---
# Entropía

**Categoría:** Información · **Símbolo:** $H(X)$

## Definición

Medida de la [[resumen/glosario/01-incertidumbre|incertidumbre]] promedio de una [[resumen/glosario/04-distribucion-de-probabilidad|distribución de probabilidad]]. Es máxima cuando todos los resultados son igualmente probables.

## Fórmula

$$
H(X) = -\sum_{i=1}^{n} p_i \log_2 p_i
$$

Símbolos:

- $p_i = P(X = x_i)$: probabilidad de cada resultado.
- $\log_2$: logaritmo en base 2, de modo que el resultado se expresa en bits. Por convenio, $0 \log 0 = 0$.

## Cómo se lee

Mide la "sorpresa" $-\log_2 p_i$ de cada resultado y la pondera por su probabilidad. Propiedades: $H(X) \ge 0$, con igualdad sólo si un resultado tiene probabilidad 1, y $H(X) \le \log_2 n$, con igualdad sólo en la distribución uniforme.

## Ejemplo

- Uniforme sobre cuatro resultados: $H = 2$ bits, el máximo posible.
- Un solo resultado posible: $H = 0$ bits, ausencia total de [[resumen/glosario/01-incertidumbre|incertidumbre]].

## Cuándo usar

Para medir qué tan impredecible es una distribución.

## Cuándo no usar

Para comparar dos distribuciones entre sí: para eso se usa la [[resumen/glosario/38-entropia-cruzada|entropía cruzada]].

## Ver también

- [[resumen/glosario/38-entropia-cruzada|Entropía cruzada]]
- [[resumen/glosario/01-incertidumbre|Incertidumbre]]
- [[resumen/glosario/35-distribucion-uniforme-discreta|Distribución uniforme discreta]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/05-informacion-inferencia/05-informacion-inferencia|05 Información e inferencia]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
