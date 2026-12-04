## Validación cruzada

**Definición.** La [[resumen/glosario/19-validacion-cruzada-k-fold|validación cruzada k-fold]] divide los datos en $k$ pliegues, entrena $k$ veces con $k - 1$ pliegues, valida cada vez con el restante y promedia las $k$ métricas. Sustituye a la partición única de entrenamiento y test, cuyo resultado depende de qué observaciones cayeron en cada lado.

**Fórmula.**

$$
\text{CV}_k(\text{modelo}) = \frac{1}{k}\sum_{i=1}^{k} m_i
$$

**Lectura en palabras.** Cada pliegue hace una vez de conjunto de validación. La métrica final es la media de las $k$ métricas obtenidas.

**Símbolos.**

- $k$: número de pliegues. Valores típicos: 5 o 10.
- $\mathcal{D}_i$: pliegue $i$.
- $m_i$: métrica calculada cuando $\mathcal{D}_i$ es el de validación.

**Ejemplo del notebook.** En el ejercicio del dataset *diabetes*, la validación cruzada con 5 pliegues da $R^2 \approx 0.48 \pm 0.05$, coherente con el $R^2 \approx 0.48$ del test único: la estimación es estable.

**Variantes.** Con $k = m$ (una observación por pliegue) se llama *leave-one-out*: muy costosa, útil con pocos datos. Con clases desbalanceadas se usa la versión estratificada (`StratifiedKFold`), que conserva la proporción de cada clase en cada pliegue.

**Cuándo usar.** Para estimar el rendimiento con datos no vistos y para comparar modelos: si dos tienen medias parecidas, es preferible el de menor dispersión entre pliegues.

**Cuándo no usar.** Con datos ordenados (por ejemplo, por $x$ o por tiempo) sin barajarlos antes: los pliegues serían franjas contiguas y no muestras representativas.
