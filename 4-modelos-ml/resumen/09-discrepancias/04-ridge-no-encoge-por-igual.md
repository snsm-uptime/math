## 4. Ridge no encoge "por igual"

**En el material.** El apunte dice que L2 "tiende a reducir todos los coeficientes por igual", y el notebook 410.1 que "penaliza todos los coeficientes por igual".

**Resolución en el resumen.** La penalización $\lambda \sum \beta_i^2$ es la misma fórmula para todos los coeficientes, pero no los reduce en la misma cantidad: encoge más los que aportan menos al ajuste. El propio notebook lo muestra en la trayectoria de coeficientes, donde cada uno baja a un ritmo distinto. El resumen dice que [[resumen/glosario/12-regularizacion-l2|Ridge]] **encoge** los coeficientes sin anularlos.
