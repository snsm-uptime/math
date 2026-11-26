## Regla del producto

**Definición.** Permite calcular la probabilidad de que ocurran dos [[resumen/glosario/09-evento|eventos]] a la vez.

**Fórmula** ([[resumen/glosario/11-eventos-independientes|eventos independientes]]):

$$
P(A \cap B) = P(A) \cdot P(B)
$$

**Fórmula general** (sin independencia):

$$
P(A \cap B) = P(A) \, P(B \mid A)
$$

**Lectura en palabras.** La probabilidad de que pasen A y B es la de A multiplicada por la de B, dado que ya pasó A. Si A no cambia la probabilidad de B, la fórmula se reduce al producto simple.

**Símbolos.**

- $P(A \cap B)$: probabilidad de que ocurran A y B a la vez.
- $P(B \mid A)$: probabilidad de B dado A.

**Ejemplo construido.** Dos lanzamientos independientes de una moneda justa. $P(\text{cara}_1 \cap \text{cara}_2) = 0.5 \cdot 0.5 = 0.25$.

**Cuándo usar.** Cuando dos [[resumen/glosario/09-evento|eventos]] ocurren en secuencia y la probabilidad del segundo no depende del primero, o cuando conoces $P(B \mid A)$.

**Cuándo no usar.** Cuando los [[resumen/glosario/09-evento|eventos]] son dependientes y multiplicas sus [[resumen/glosario/14-probabilidad-marginal|probabilidades marginales]]. Por ejemplo, extraer dos cartas de una baraja sin reemplazo no es independiente.
