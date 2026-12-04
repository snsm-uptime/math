---
aliases: ["Regularización L1 (Lasso)"]
categoria: "Modelos de machine learning"
---
# Regularización L1 (Lasso)

**Categoría:** Modelos de machine learning

## Definición

Término λ·Σ|β_i| que se suma al coste y tiende a poner coeficientes exactamente a cero, como selección automática de variables.

## Fórmula

$$
J_{L1}(\beta) = J(\beta) + \lambda \sum_{i=1}^{n} \lvert \beta_i \rvert
$$

## Cómo se lee

El coste más $\lambda$ veces la suma de los valores absolutos de los coeficientes.

## Ejemplo

Con `alpha = 0.1` sobre los datos del apunte, Lasso da $\beta_1 = 1.87$ frente a 1.95 sin regularizar. Con $\lambda$ creciente, los coeficientes llegan a cero uno a uno.

## Cuándo usar

Cuando muchas variables sobran: actúa como selección automática de variables.

## Cuándo no usar

Con grupos de variables correlacionadas: se queda con una y descarta las demás. Usa ElasticNet.

## Ver también

- [[resumen/glosario/12-regularizacion-l2|Regularización L2 (Ridge)]]
- [[resumen/glosario/09-sobreajuste|Sobreajuste]]

## Aparece en

- [[resumen/00-leeme/00-leeme|00 Resumen de modelos de machine learning]]
- [[resumen/02-ajuste-y-validacion/02-ajuste-y-validacion|02 Ajuste y validación]]
