---
aliases: ["Regularización L2 (Ridge)"]
categoria: "Modelos de machine learning"
---
# Regularización L2 (Ridge)

**Categoría:** Modelos de machine learning

## Definición

Término λ·Σβ_i² que se suma al coste y encoge los coeficientes sin anularlos.

## Fórmula

$$
J_{L2}(\beta) = J(\beta) + \lambda \sum_{i=1}^{n} \beta_i^2
$$

## Cómo se lee

El coste más $\lambda$ veces la suma de los coeficientes al cuadrado.

## Ejemplo

Con `alpha = 0.1` sobre los datos del apunte, Ridge da $\beta_1 \approx 1.912$. `LogisticRegression` aplica L2 por defecto con `C = 1`.

## Cuándo usar

Cuando todas las variables aportan algo o hay multicolinealidad.

## Cuándo no usar

Si necesitas descartar variables: Ridge no anula ningún coeficiente.

## Ver también

- [[resumen/glosario/11-regularizacion-l1|Regularización L1 (Lasso)]]
- [[resumen/glosario/09-sobreajuste|Sobreajuste]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
- [[resumen/09-discrepancias/09-discrepancias|09 Discrepancias del material]]
