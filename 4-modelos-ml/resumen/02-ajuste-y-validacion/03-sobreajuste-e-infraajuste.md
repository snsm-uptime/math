## Sobreajuste e infraajuste

**Definición.** El [[resumen/glosario/10-infraajuste|infraajuste]] ocurre cuando el modelo es demasiado simple para captar el patrón: sesgo alto, varianza baja, falla en entrenamiento y en datos nuevos. El [[resumen/glosario/09-sobreajuste|sobreajuste]] ocurre cuando el modelo memoriza el ruido del entrenamiento: sesgo bajo, varianza alta, acierta en entrenamiento y falla en datos nuevos. Entre ambos está el buen ajuste, que generaliza.

**Lectura en palabras.** La analogía del notebook es un estudiante ante un examen. Infraajuste: apenas estudia y falla en todo. Sobreajuste: memoriza los ejercicios resueltos palabra por palabra y se hunde en cuanto el examen los cambia. Buen ajuste: entiende el concepto y resuelve también lo nuevo.

**Ejemplo del notebook.** Con los mismos datos ruidosos: el polinomio de grado 1 infraajusta, el de grado 4 equilibra y el de grado 15 sobreajusta, con un $R^2$ de entrenamiento altísimo y una curva que se aleja de la función real entre los puntos.

**Cómo se detecta.** Compara la métrica en entrenamiento y en datos no vistos:

- Entrenamiento alto y test bajo: sobreajuste.
- Los dos bajos: infraajuste.
- Los dos altos y próximos: buen ajuste.

**Cuándo usar.** Este diagnóstico, siempre que un modelo se va a entregar: una métrica de entrenamiento alta no garantiza que generalice.

**Cuándo no usar.** No diagnostiques con una sola partición afortunada: usa [[resumen/glosario/19-validacion-cruzada-k-fold|validación cruzada]] o curvas de aprendizaje.
