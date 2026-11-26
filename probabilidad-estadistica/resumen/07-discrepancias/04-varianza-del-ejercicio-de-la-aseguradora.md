## 4. Varianza del ejercicio de la aseguradora

**En el apunte.** Una aseguradora paga 100 000 € con probabilidad 0.01 y nada con probabilidad 0.99. La [[resumen/glosario/05-esperanza|esperanza]] es 1 000 €. La solución escrita da:

$$
\operatorname{Var}(X) = 98\,019\,900\ \text{€}^2
$$

**Cálculo correcto.**

$$
\operatorname{Var}(X) = 0.01 \cdot (100\,000 - 1\,000)^2 + 0.99 \cdot (0 - 1\,000)^2 = 98\,010\,000 + 990\,000 = 99\,000\,000\ \text{€}^2
$$

El propio notebook del curso, en la celda de comprobación numérica, imprime 99 000 000 €². La solución escrita es un error de cálculo.

**Resolución en el resumen.** El valor correcto es 99 000 000 €². Es un error de cálculo y no un término, así que no va al glosario.
