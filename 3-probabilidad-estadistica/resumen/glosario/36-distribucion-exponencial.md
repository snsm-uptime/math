---
aliases: ["Distribución exponencial"]
categoria: "Distribuciones"
---
# Distribución exponencial

**Categoría:** Distribuciones · **Símbolo:** $\operatorname{Exp}(\lambda)$

## Definición

Distribución continua que modela el tiempo entre [[resumen/glosario/09-evento|eventos]] sucesivos de un proceso de [[resumen/glosario/33-distribucion-de-poisson|Poisson]], con tasa $\lambda$. Su media es $1/\lambda$.

## Fórmula

$$
f(x) = \lambda e^{-\lambda x}, \qquad x \ge 0
$$

Símbolos:

- $\lambda$: tasa de [[resumen/glosario/09-evento|eventos]] por unidad de tiempo.
- $x$: tiempo transcurrido.

## Cómo se lee

Los tiempos cortos son más probables que los largos. Tiene falta de memoria: $P(X > s + t \mid X > s) = P(X > t)$, así que lo que ya esperaste no cambia lo que te queda por esperar.

## Ejemplo

Con $\lambda = 0.1$ por minuto, el tiempo medio entre [[resumen/glosario/09-evento|eventos]] es $1/0.1 = 10$ minutos. No es un conteo: el conteo de [[resumen/glosario/09-evento|eventos]] es una [[resumen/glosario/33-distribucion-de-poisson|distribución de Poisson]].

## Cuándo usar

Tiempo entre llegadas de clientes, duración de llamadas o tiempo de espera en una cola, con [[resumen/glosario/11-eventos-independientes|eventos independientes]] y tasa constante.

## Cuándo no usar

Cuando el riesgo cambia con el tiempo transcurrido, como el desgaste de una pieza.

## Ver también

- [[resumen/glosario/33-distribucion-de-poisson|Distribución de Poisson]]
- [[resumen/glosario/34-distribucion-uniforme-continua|Distribución uniforme continua]]
- [[resumen/glosario/05-esperanza|Esperanza]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/04-distribuciones/04-distribuciones|04 Distribuciones]]
- [[resumen/05b-ajuste-a-distribucion/05b-ajuste-a-distribucion|05b Ajuste a una distribución]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
- [[resumen/08-comprobacion-final/08-comprobacion-final|08 Comprobación final]]
