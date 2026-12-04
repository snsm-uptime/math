## Parámetros C y gamma

**Definición.** $C$ controla cuánto se penalizan los puntos del lado equivocado del margen. $\gamma$ controla la escala de la similitud en el kernel RBF (o polinómico): lo lejos que llega la influencia de cada vector de soporte.

**Lectura en palabras.**

- $C$ alto: margen estrecho que tolera pocos errores; riesgo de [[resumen/glosario/09-sobreajuste|sobreajuste]].
- $C$ bajo: margen ancho que tolera más errores; mejor generalización, peor clasificación cerca de la frontera.
- $\gamma$ pequeño: cada vector de soporte influye lejos; frontera suave, riesgo de [[resumen/glosario/10-infraajuste|infraajuste]].
- $\gamma$ grande: cada vector influye solo en su entorno; frontera que se retuerce, riesgo de sobreajuste.

**Símbolos.**

- $C$: penalización de los errores de margen (parámetro `C`).
- $\gamma$: escala del kernel RBF (parámetro `gamma`).

**Ejemplo del notebook (dos lunas, kernel RBF).** $C = 0.1$: frontera suave con varios puntos mal clasificados. $C = 1$: equilibrio. $C = 100$: frontera muy compleja que se ajusta a cada punto. Con $C = 1$ fijo: $\gamma = 0.1$ da una frontera casi lineal, $\gamma = 1$ se adapta a la luna y $\gamma = 10$ dibuja "burbujas" alrededor de los puntos.

**Cuándo usar.** Ajusta $C$ y $\gamma$ juntos con `GridSearchCV`, que prueba combinaciones con validación cruzada: interactúan fuertemente. Estandariza antes con `StandardScaler`.

**Cuándo no usar.** No los ajustes por separado ni mirando solo la tasa de aciertos de entrenamiento.

**Otros aspectos.** La SVM es binaria por definición; `scikit-learn` la extiende a varias clases con esquemas *One-vs-One* o *One-vs-Rest*. Para regresión existe `SVR`.
