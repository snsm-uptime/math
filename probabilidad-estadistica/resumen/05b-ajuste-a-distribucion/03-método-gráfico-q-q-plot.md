## Método gráfico: Q-Q plot

Un Q-Q plot compara los cuantiles de la muestra con los cuantiles teóricos. Diagnostica **dónde** falla el ajuste, no sólo si falla.

**Construcción.** Ordena las observaciones $x_{(1)} \le \dots \le x_{(n)}$ y asígnales posiciones $p_i = (i - 0.5)/n$. Cada punto es $(F^{-1}(p_i), x_{(i)})$.

**Cómo leerlo.**

- Los puntos sobre la diagonal indican que la muestra sigue $F$.
- Una curvatura sistemática indica asimetría.
- Los extremos que se separan de la recta indican colas más pesadas o más ligeras de lo esperado.
- Un punto aislado lejos de la recta indica un valor atípico.

**Cuándo usar.** Para diagnosticar el tipo de desajuste, antes o junto a un test numérico.

Los dos métodos se complementan: el test numérico **cuantifica** el ajuste y el Q-Q plot **diagnostica** dónde se rompe.
