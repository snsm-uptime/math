---
aliases: ["Distribución de Poisson"]
categoria: "Distribuciones"
---
# Distribución de Poisson

**Categoría:** Distribuciones · **Símbolo:** $\operatorname{Poisson}(\lambda)$

## Definición

Distribución discreta que modela el número de [[resumen/glosario/09-evento|eventos]] raros que ocurren en un intervalo fijo de tiempo o espacio, con tasa promedio $\lambda$.

## Fórmula

$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \dots
$$

Símbolos:

- $\lambda$: número medio de [[resumen/glosario/09-evento|eventos]] en el intervalo. Es a la vez la [[resumen/glosario/05-esperanza|esperanza]] y la [[resumen/glosario/06-varianza|varianza]]: $\mathbb{E}[X] = \operatorname{Var}[X] = \lambda$.
- $k!$: factorial de $k$.

## Cómo se lee

Aparece como límite de una [[resumen/glosario/31-distribucion-binomial|binomial]] con muchísimos intentos y una probabilidad de éxito minúscula, manteniendo $\lambda = np$ constante.

## Ejemplo

Con $\lambda = 5$ llamadas por minuto: $P(X = 3) = \frac{5^3 e^{-5}}{3!} \approx 0.140$.

## Cuándo usar

Conteos de [[resumen/glosario/11-eventos-independientes|eventos independientes]] en un intervalo fijo con tasa conocida: llamadas, correos, errores de tipeo.

## Cuándo no usar

Si hay un número fijo de ensayos con $p$ no minúscula (usa la [[resumen/glosario/31-distribucion-binomial|binomial]]) o si quieres el tiempo entre [[resumen/glosario/09-evento|eventos]] (usa la [[resumen/glosario/36-distribucion-exponencial|exponencial]]).

## Ver también

- [[resumen/glosario/31-distribucion-binomial|Distribución binomial]]
- [[resumen/glosario/36-distribucion-exponencial|Distribución exponencial]]
- [[resumen/glosario/05-esperanza|Esperanza]]
- [[resumen/glosario/06-varianza|Varianza]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
- [[resumen/05b-ajuste-a-distribucion/05b-ajuste-a-distribucion|05b Ajuste a una distribución]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
