# Estructura del resumen segmentado

Modelo de referencia: `3-probabilidad-estadistica/resumen/`. Cada tema genera la misma estructura en `<carpeta>/resumen/`. La carpeta del tema (`<carpeta>`) es la raíz de los enlaces: todo enlace empieza por `resumen/`.

## Árbol

```
<carpeta>/resumen/
  00-leeme/
    00-leeme.md                          índice del resumen (nota de carpeta)
    01-orden-de-lectura.md               tabla: orden, segmento, prioridad, contenido
    02-cómo-está-escrito-cada-segmento.md
    03-convenciones.md                   terminología, notación, cifras, código
  NN-<segmento>/                         uno por bloque del apunte, entre 4 y 9
    NN-<segmento>.md                     nota de carpeta: título, prioridad, lista de notas
    01-<concepto>.md ...                 una nota por concepto o fórmula
    MM-preguntas-de-validación.md        3 o más preguntas con respuesta oculta
    <segmento>-ejemplos.ipynb            sólo si existe skills/teacher/ejemplos/NN-<segmento>.json
  NN-glosario-notacion/                  cada símbolo con su nombre en español, por área
  NN-discrepancias/                      lugares donde el material se contradice o contradice al glosario
  NN-comprobacion-final/                 preguntas mixtas de todos los segmentos
  glosario/
    00-indice.md                         lista de las notas de término, por categoría
    NN-<termino-sin-tildes>.md           una nota por término de GLOSSARY.md usado en el tema
```

Los nombres de archivo de segmentos y notas van en minúsculas con guiones y conservan las tildes (`07-preguntas-de-validación.md`). Las notas del glosario usan slugs sin tildes (`16-precision.md`).

## Nota de carpeta

La nota que lleva el nombre de su carpeta abre el segmento:

```markdown
# <Título del segmento>

**Prioridad: P1.** <Por qué se lee en este orden, en una frase.>

%% Begin Waypoint %%
- [[01-<concepto>]]
- [[02-<concepto>]]
- [[MM-preguntas-de-validación]]

%% End Waypoint %%
```

El bloque Waypoint lista las notas de la carpeta en orden. El plugin Waypoint de Obsidian lo mantiene; la skill lo escribe completo para que funcione sin el plugin.

## Nota de concepto

Una nota por concepto. Empieza por `## <Concepto>` y usa estas etiquetas en negrita, en este orden. Las que no apliquen se omiten, salvo **Definición** y **Cuándo usar**, que son obligatorias.

```markdown
## <Concepto>

**Definición.** <Qué es o qué mide, en una o dos frases.>

**Fórmula.**

$$
<expresión en LaTeX>
$$

**Lectura en palabras.** <La fórmula leída en voz alta.>

**Símbolos.**

- $x$: <significado>.

**Ejemplo.** <Caso numérico del material, o construido con sus mismos datos. Nunca valores inventados sin decirlo.>

**Cuándo usar.** <Criterio.>

**Cuándo no usar.** <Criterio.>
```

Las fórmulas van siempre en LaTeX (`$...$` y `$$...$$`), nunca en Unicode copiado del PDF. Si el PDF pierde los símbolos al extraer el texto, reescribe la fórmula a partir del notebook o del contexto, y si no se puede reconstruir, anótalo en discrepancias.

## Preguntas de validación

```markdown
## Preguntas de validación

**1. (Conocer)** <pregunta>

<details>
<summary>Respuesta</summary>

<respuesta con el porqué>

</details>
```

Cada segmento lleva al menos tres preguntas y mezcla los niveles **Conocer**, **Aplicar** y **Elegir**. Las respuestas numéricas se calculan, no se estiman.

## Nota de término (glosario/)

`scripts/glosario_notas.py` crea el esqueleto con la definición de `GLOSSARY.md` y mantiene la sección **Aparece en**. El agente completa el resto:

```markdown
---
aliases: ["<Término>"]
categoria: "<sección de GLOSSARY.md>"
---
# <Término>

**Categoría:** <sección> · **Símbolo:** $<símbolo>$

## Definición
## Fórmula
## Cómo se lee
## Ejemplo
## Cuándo usar
## Cuándo no usar
## Ver también
## Aparece en
```

## Enlaces y términos

- Todo enlace es `[[resumen/<ruta sin .md>|Etiqueta]]`. En tablas, la barra se escapa: `[[resumen/...\|Etiqueta]]`.
- La primera aparición de un término de `GLOSSARY.md` en cada nota enlaza a su nota de `glosario/`.
- Los términos de otra sección de `GLOSSARY.md` que el tema no posee (por ejemplo Entropía en un tema de modelos) se escriben en negrita sin enlace: su nota vive en el resumen del tema dueño.
- Un término de `_Evitar_` sólo aparece dentro de las discrepancias o entre paréntesis como "(en el material, *Overfitting*)".

## Qué comprueba `verificar_resumen.py`

- Existen `00-leeme/00-leeme.md` y `glosario/00-indice.md`.
- Cada carpeta de segmento tiene su nota de carpeta y su bloque Waypoint lista exactamente las notas de la carpeta.
- Cada carpeta de contenido tiene una nota de preguntas con al menos tres `<details>`.
- Cada nota de concepto tiene **Definición** y **Cuándo usar**.
- Todo `[[resumen/...]]` apunta a un archivo que existe.
- No hay términos de `_Evitar_` fuera de discrepancias ni de un paréntesis "en el material".
- Los `$$` están cerrados y no quedan fórmulas vacías.
- Las notas de término no tienen secciones vacías.
