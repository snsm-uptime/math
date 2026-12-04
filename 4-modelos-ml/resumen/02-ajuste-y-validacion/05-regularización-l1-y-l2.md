## Regularización L1 y L2

**Definición.** Se suma a la [[resumen/glosario/08-funcion-de-coste|función de coste]] un término que penaliza los coeficientes grandes, para combatir el [[resumen/glosario/09-sobreajuste|sobreajuste]]. La [[resumen/glosario/11-regularizacion-l1|regularización L1 (Lasso)]] penaliza el valor absoluto y pone coeficientes exactamente a cero. La [[resumen/glosario/12-regularizacion-l2|regularización L2 (Ridge)]] penaliza el cuadrado y encoge los coeficientes sin anularlos.

**Fórmula.**

$$
J_{L1}(\beta) = J(\beta) + \lambda \sum_{i=1}^{n} \lvert \beta_i \rvert
$$

$$
J_{L2}(\beta) = J(\beta) + \lambda \sum_{i=1}^{n} \beta_i^2
$$

**Lectura en palabras.** El coste original más $\lambda$ veces el tamaño de los coeficientes. Cuanto mayor es $\lambda$, más caro sale tener coeficientes grandes.

**Símbolos.**

- $\lambda$: intensidad de la regularización. En `scikit-learn` se llama `alpha` en `Lasso` y `Ridge`, y `C` $\approx 1/\lambda$ en `LogisticRegression`.
- $n$: número de coeficientes penalizados. El intercepto no se penaliza.

**Ejemplo.** Con los datos del apunte, $x = (1, 2, 3, 4)$ e $y = (2, 4, 5.8, 7.9)$, y `alpha = 0.1`: la regresión lineal da $\beta_1 = 1.95$, Ridge $\approx 1.912$ y Lasso $= 1.87$. En la trayectoria de coeficientes del notebook, al barrer $\lambda$ de $10^{-2}$ a $10^{3}$, Ridge encoge todos suavemente y Lasso los va llevando a cero uno a uno.

**ElasticNet** combina las dos penalizaciones. Su parámetro `l1_ratio` va de 0 (como Ridge) a 1 (como Lasso). Es útil con grupos de variables correlacionadas: Lasso se queda con una y descarta las demás, ElasticNet las trata como grupo.

**Cuándo usar.** L1, cuando sospechas que muchas variables sobran y quieres una selección automática. L2, cuando todas aportan algo o hay multicolinealidad. En ambos casos, cuando hay muchas variables y el modelo sobreajusta.

**Cuándo no usar.** Cuando el modelo no sobreajusta: en el ejercicio de *diabetes*, con `alpha = 1.0` Ridge y Lasso **empeoran** el $R^2$ de test, porque la regresión lineal ya generalizaba y la penalización le quita capacidad. Tampoco sin estandarizar antes: la penalización trataría distinto a variables con escalas distintas.
