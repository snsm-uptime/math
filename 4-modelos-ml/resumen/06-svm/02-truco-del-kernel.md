## Truco del kernel

**Definición.** Un kernel $K(\mathbf{x}, \mathbf{x}')$ mide la similitud entre dos observaciones. Al sustituir el producto escalar de la SVM por un kernel, el modelo traza fronteras curvas sin cambiar el algoritmo: funciona como si llevara los datos a un espacio donde sí son separables por un hiperplano, sin calcular esa transformación.

**Fórmula** (ejemplo del apunte):

$$
x \mapsto (x, x^2)
$$

**Lectura en palabras.** En el apunte, dos puntos en una recta, $x = 2$ (azul) y $x = 3$ (rojo), pasan a $(2, 4)$ y $(3, 9)$: en el plano transformado se separan con una recta. El kernel consigue ese efecto sin construir las nuevas coordenadas.

**Símbolos.**

- $K(\mathbf{x}, \mathbf{x}')$: kernel, similitud entre $\mathbf{x}$ y $\mathbf{x}'$.

**Kernels habituales.**

| Kernel | Frontera | Cuándo usarlo |
|--------|----------|---------------|
| Lineal | Recta | Muchas variables y clases bien separadas |
| Polinómico | Curva polinómica | Se intuye una relación polinómica |
| RBF (gaussiano) | Curva flexible y local | Por defecto, cuando no se conoce la forma de la frontera |

**Ejemplo del notebook.** Sobre datos con forma de dos lunas, el kernel lineal no separa las clases, el polinómico lo consigue de forma forzada y el RBF se adapta a la curva con una tasa de aciertos muy superior.

**Cuándo usar.** El RBF, cuando la frontera es curva y no se conoce su forma. Es el kernel por defecto de `SVC`.

**Cuándo no usar.** Con datasets grandes: el coste computacional crece mucho con el número de observaciones.
