## Métodos numéricos

Calculan un estadístico y un [[resumen/glosario/42-valor-p|valor P]] que cuantifican la discrepancia entre los datos y la distribución candidata.

- **Kolmogorov-Smirnov**: mide la distancia máxima entre la distribución empírica $F_n$ y la teórica $F$:

$$
D_n = \sup_x \lvert F_n(x) - F(x) \rvert
$$

  Es sensible a diferencias en el centro de la distribución.

- **Anderson-Darling**: versión ponderada de Kolmogorov-Smirnov. Da más peso a las colas, así que detecta mejor las diferencias en los extremos.

- **Shapiro-Wilk**: específico para normalidad. No sirve para otras distribuciones.

**Cuándo usar Anderson-Darling.** Cuando te preocupan las colas, por ejemplo en datos con valores extremos.

**Cuándo usar Shapiro-Wilk.** Sólo para comprobar normalidad.
