## Regla de la suma

**Definición.** Calcula la probabilidad de que ocurra al menos uno de dos [[resumen/glosario/09-evento|eventos]].

**Fórmula general:**

$$
P(A \cup B) = P(A) + P(B) - P(A \cap B)
$$

**Caso de [[resumen/glosario/10-eventos-mutuamente-excluyentes|eventos mutuamente excluyentes]].** Si $A \cap B = \emptyset$, el término de intersección es cero y la fórmula queda:

$$
P(A \cup B) = P(A) + P(B)
$$

**Lectura en palabras.** Suma las probabilidades de A y de B, pero resta la parte que tienen en común para no contarla dos veces.

**Símbolos.**

- $P(A \cup B)$: probabilidad de que ocurra A, B o ambos.
- $P(A \cap B)$: probabilidad de que ocurran A y B a la vez.

**Ejemplo construido.** Un dado justo: $A$ = sacar un número par, $B$ = sacar un número mayor que 4. $P(A) = 3/6$, $P(B) = 2/6$, $P(A \cap B) = P(\{6\}) = 1/6$. Entonces $P(A \cup B) = 3/6 + 2/6 - 1/6 = 4/6$.

**Cuándo usar.** Para la probabilidad de la unión de dos [[resumen/glosario/09-evento|eventos]] cualesquiera. La fórmula general siempre sirve.

**Cuándo no usar.** Cuando los [[resumen/glosario/09-evento|eventos]] se solapan y omites el término de intersección. Ver [[resumen/07-discrepancias/07-discrepancias|07 Discrepancias]]: el apunte presenta la fórmula general como si sólo aplicara a [[resumen/glosario/10-eventos-mutuamente-excluyentes|eventos excluyentes]].
