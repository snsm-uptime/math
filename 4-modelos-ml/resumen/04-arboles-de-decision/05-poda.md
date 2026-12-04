## Poda

**Definición.** Formas de evitar árboles demasiado complejos. La poda a priori (*pre-pruning*) limita el crecimiento con `max_depth`. La poda a posteriori por coste-complejidad (*cost-complexity pruning*) recorta un árbol ya entrenado penalizando su número de hojas.

**Fórmula.**

$$
R_\alpha(T) = R(T) + \alpha\,\lvert T \rvert
$$

**Lectura en palabras.** El coste de un árbol es su error más $\alpha$ por cada hoja. Cuanto mayor es $\alpha$, más se castiga la complejidad y más pequeño queda el árbol.

**Símbolos.**

- $T$: árbol.
- $R(T)$: error del árbol.
- $\lvert T \rvert$: número de hojas.
- $\alpha$: parámetro de complejidad (`ccp_alpha` en `scikit-learn`).

**Ejemplo del notebook (breast cancer).** Con validación cruzada sobre `max_depth`: profundidad 1 da una tasa de aciertos $\approx 0.90$ ([[resumen/glosario/10-infraajuste|infraajuste]]), profundidad 2 la mejor, $\approx 0.93$, y a partir de ahí no mejora. Se elige `max_depth=2`: el mismo rendimiento con un árbol más pequeño. Con la poda a posteriori, la tasa de aciertos de entrenamiento baja al aumentar $\alpha$ y la de test mejora hasta un $\alpha$ óptimo.

**Cuándo usar.** Siempre que el árbol vaya a usarse con datos nuevos. Elige la profundidad más pequeña a partir de la cual la métrica deja de mejorar.

**Cuándo no usar.** Con $\alpha$ o una profundidad tan restrictivos que el árbol pierda los cortes útiles: vuelve al infraajuste.
