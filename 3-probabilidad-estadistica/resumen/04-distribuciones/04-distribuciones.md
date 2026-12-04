# Distribuciones de probabilidad

**Prioridad: P2.** Es el vocabulario para modelar datos. Cada distribución puede estudiarse por separado.

Una **[[resumen/glosario/04-distribucion-de-probabilidad|distribución de probabilidad]]** describe los valores que puede tomar una [[resumen/glosario/03-variable-aleatoria|variable aleatoria]] y la probabilidad de cada uno. Las distribuciones discretas asignan probabilidad a valores aislados; las continuas usan una densidad $f(x)$ cuya integral sobre un intervalo da la probabilidad.

Para elegir distribución, pregúntate primero qué se cuenta o qué se mide:

| Lo que describe el fenómeno | Distribución |
|-----------------------------|--------------|
| Número de éxitos en $n$ ensayos fijos | [[resumen/glosario/31-distribucion-binomial\|Binomial]] |
| Valor medido alrededor de un centro, con simetría | [[resumen/glosario/32-distribucion-normal\|Normal]] |
| Número de [[resumen/glosario/09-evento\|eventos]] raros en un intervalo | [[resumen/glosario/33-distribucion-de-poisson\|Poisson]] |
| Cualquier valor igualmente probable en un intervalo | [[resumen/glosario/34-distribucion-uniforme-continua\|Uniforme continua]] |
| Cualquier entero igualmente probable en un rango | [[resumen/glosario/35-distribucion-uniforme-discreta\|Uniforme discreta]] |
| Tiempo entre [[resumen/glosario/09-evento\|eventos]] sucesivos de un proceso de [[resumen/glosario/33-distribucion-de-poisson\|Poisson]] | [[resumen/glosario/36-distribucion-exponencial\|Exponencial]] |

%% Begin Waypoint %%
- [[01-binomial]]
- [[02-normal]]
- [[03-poisson]]
- [[04-uniforme-continua]]
- [[05-uniforme-discreta]]
- [[06-exponencial]]
- [[07-python-de-referencia]]
- [[08-preguntas-de-validación]]

%% End Waypoint %%
