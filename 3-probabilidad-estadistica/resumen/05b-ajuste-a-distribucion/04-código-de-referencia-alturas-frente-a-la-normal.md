## Código de referencia: alturas frente a la normal

Fragmento del notebook del curso (celda 67). Compara las alturas de `heights_data.csv` con una [[resumen/glosario/32-distribucion-normal|normal]].

```python
file_path   = "heights_data.csv"
column_name = "Height (cm)"

heights_df  = pd.read_csv(file_path)
heights     = heights_df[column_name].dropna().values

fig, ax = plt.subplots(figsize=(6, 6))
stats.probplot(heights, dist="norm", plot=ax)
```

- `file_path` y `column_name` fijan el archivo y la columna con las alturas en centímetros.
- `pd.read_csv` carga el archivo en un DataFrame de pandas.
- `dropna()` elimina los valores ausentes. `.values` convierte la columna en un arreglo de NumPy.
- `stats.probplot(heights, dist="norm", plot=ax)` ordena las alturas, calcula los cuantiles teóricos de una [[resumen/glosario/32-distribucion-normal|normal]] y dibuja el Q-Q plot en el eje `ax`. Su argumento `dist` elige la distribución teórica; con `"norm"`, es la [[resumen/glosario/32-distribucion-normal|normal]].

El resto del código sólo fija título y etiquetas de los ejes: el eje horizontal son los cuantiles teóricos y el vertical, las alturas muestrales.

**Lectura.** Si los puntos siguen la recta, las alturas son compatibles con la [[resumen/glosario/32-distribucion-normal|normal]]. Las desviaciones en los extremos señalan colas distintas a las de la [[resumen/glosario/32-distribucion-normal|normal]].
