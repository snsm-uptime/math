---
aliases: ["Entropía cruzada"]
categoria: "Información"
---
# Entropía cruzada

**Categoría:** Información · **Símbolo:** $H(P, Q)$

## Definición

Medida de la diferencia entre una distribución real $P$ y una distribución predicha $Q$. Minimizarla es un objetivo común al entrenar modelos de clasificación.

## Fórmula

$$
H(P, Q) = -\sum_{i} P(c_i) \log_2 Q(c_i)
$$

Símbolos:

- $P(c_i)$: probabilidad real de la clase $c_i$.
- $Q(c_i)$: probabilidad predicha por el modelo para esa clase.

## Cómo se lee

Es mayor cuanto más difieren las dos distribuciones. Minimizarla acerca las predicciones a los datos reales.

## Ejemplo

Clase real $P = (1, 0)$. Con $Q = (0.9, 0.1)$, $H = -\log_2 0.9 \approx 0.152$ bits. Con $Q = (0.5, 0.5)$, $H = 1$ bit.

## Cuándo usar

Como función de pérdida al entrenar o evaluar un modelo que predice probabilidades de clase.

## Cuándo no usar

Para medir la [[resumen/glosario/01-incertidumbre|incertidumbre]] de una sola distribución: para eso se usa la [[resumen/glosario/37-entropia|entropía]].

## Ver también

- [[resumen/glosario/37-entropia|Entropía]]
- [[resumen/glosario/04-distribucion-de-probabilidad|Distribución de probabilidad]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Leeme]]
- [[resumen/05-informacion-inferencia/05-informacion-inferencia|05 Información e inferencia]]
- [[resumen/06-glosario-notacion/06-glosario-notacion|06 Glosario de notación]]
