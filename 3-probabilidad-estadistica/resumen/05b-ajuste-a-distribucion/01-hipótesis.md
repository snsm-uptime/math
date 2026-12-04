## Hipótesis

$$
H_0: X \sim F \qquad \text{frente a} \qquad H_a: X \not\sim F
$$

**Símbolos.**

- $X \sim F$: la variable sigue la distribución $F$.
- $H_0$: la muestra sigue $F$.
- $H_a$: la muestra no sigue $F$. El apunte la escribe como $H_1$.

**Lectura del [[resumen/glosario/42-valor-p|valor P]].** Un [[resumen/glosario/42-valor-p|valor P]] bajo indica que los datos son poco compatibles con $F$, y se rechaza [[resumen/glosario/40-hipotesis-nula|H₀]]. Un [[resumen/glosario/42-valor-p|valor P]] alto no demuestra que $F$ sea correcta; sólo indica que no hay evidencia en contra.

**Cuándo usar.** Antes de aplicar un método que asume una distribución: la prueba t asume normalidad, los modelos lineales asumen residuos normales, y los procesos de llegadas se modelan con [[resumen/glosario/33-distribucion-de-poisson|Poisson]].

**Cuándo no usar.** Con muestras muy pequeñas, donde el test tiene poca potencia y casi siempre "no rechaza". Tampoco sustituye la inspección visual: un test puede no rechazar y aun así mostrar un patrón claro en los extremos.
