## Árbol de decisión

**Definición.** Un [[resumen/glosario/03-arbol-de-decision|árbol de decisión]] divide los datos con preguntas del tipo "¿es $x_j \le t$?". Cada nodo interno es una pregunta sobre una variable, cada rama una respuesta y cada hoja una predicción. Aprender el árbol es descubrir qué preguntas hacer y en qué orden.

**Lectura en palabras.** Como el juego de las "20 preguntas" o el "¿Quién es quién?": cada respuesta descarta parte de las posibilidades hasta quedarse con una.

**Ejemplo del notebook.** Con clientes descritos por edad e ingresos, el árbol muestra qué variables deciden antes la compra. `scikit-learn` calcula una importancia por variable según cuánto reduce la impureza cuando se usa para dividir.

**Propiedades.**

- Cada corte mira una sola variable, así que las regiones de decisión son rectángulos.
- No hace falta escalar las variables: la respuesta a "¿es $x_1 \le t$?" depende solo del orden de los valores.
- Sin límite de profundidad acierta casi el 100 % del entrenamiento, salvo observaciones idénticas con etiquetas distintas.

**Cuándo usar.** Datos tabulares, sobre todo cuando hay que explicar las decisiones del modelo con reglas "si ocurre esto, entonces…".

**Cuándo no usar.** Sin limitar su crecimiento: tiende al [[resumen/glosario/09-sobreajuste|sobreajuste]]. Si el problema es complejo, un solo árbol no capta todos los matices: usa un ensamble.
