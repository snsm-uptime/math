## Preguntas de validación

**1. (Aplicar)** Un hiperplano tiene $\lVert \mathbf{w} \rVert = 4$. ¿Cuánto mide el margen?

<details>
<summary>Respuesta</summary>

$2/\lVert \mathbf{w} \rVert = 2/4 = 0.5$.

</details>

**2. (Conocer)** ¿Por qué maximizar el margen equivale a minimizar $\frac{1}{2}\lVert \mathbf{w} \rVert^2$?

<details>
<summary>Respuesta</summary>

Porque el margen mide $2/\lVert \mathbf{w} \rVert$: crece cuando $\lVert \mathbf{w} \rVert$ decrece. Minimizar el cuadrado (con el factor $\tfrac12$) da el mismo $\mathbf{w}$ y es más cómodo de derivar.

</details>

**3. (Elegir)** Las clases tienen forma de lunas entrelazadas y no conoces la forma de la frontera. ¿Qué kernel usas?

<details>
<summary>Respuesta</summary>

RBF. Crea fronteras curvas, flexibles y locales, y es la opción por defecto cuando no se conoce la forma de la frontera.

</details>

**4. (Elegir)** Con kernel RBF, la frontera dibuja burbujas alrededor de cada punto. ¿Subes o bajas $\gamma$?

<details>
<summary>Respuesta</summary>

Lo bajas. Un $\gamma$ grande hace que cada vector de soporte influya solo en su entorno, y el modelo sobreajusta.

</details>
