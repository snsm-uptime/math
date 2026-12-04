## Regresión polinomial

**Definición.** Extensión de la [[resumen/glosario/04-regresion-lineal|regresión lineal]] para relaciones curvas: se añaden como nuevas variables las potencias $x^2, \dots, x^d$ y se ajusta una regresión lineal sobre ese espacio ampliado.

**Fórmula.**

$$
\hat y = \beta_0 + \beta_1 x + \beta_2 x^2 + \dots + \beta_d x^d
$$

**Lectura en palabras.** Sigue siendo lineal en los coeficientes $\beta$; lo que cambia son las variables, que ahora incluyen potencias de $x$.

**Símbolos.**

- $d$: grado del polinomio.
- $x^j$: potencia $j$ de la variable original.

**Ejemplo del notebook.** Sobre datos generados con una curva conocida, el grado 1 no capta la curvatura, el grado 4 sigue la tendencia sin perseguir el ruido y el grado 15 oscila entre los puntos. En el ejercicio de *diabetes*, el grado 2 lleva las 10 variables a 65, sube el $R^2$ de entrenamiento a $\approx 0.61$ y baja el de test a $\approx 0.41$.

**Cuándo usar.** Cuando los residuos de la regresión lineal muestran una curva suave.

**Cuándo no usar.** Con grados altos o con muchas variables: el número de términos crece rápido y el modelo cae en [[resumen/glosario/09-sobreajuste|sobreajuste]].
