"""Celdas de título y mapa (1-2), fórmulas (4) y cuándo usar (7)."""
import re

BLOQUE = re.compile(r"\$\$(.+?)\$\$", re.S)


def etiqueta(ruta):
    """Nombre legible de una nota a partir de su archivo: 01-regla-de-la-suma -> Regla de la suma."""
    nombre = re.sub(r"^\d+[a-z]?-", "", ruta.stem).replace("-", " ")
    return nombre[:1].upper() + nombre[1:]


def limpiar(texto):
    """Quita negritas y enlaces wiki para usar como nombre de celda. La math inline se conserva:
    quitarla dejaba frases como "los parámetros  (intercepto)" sin sus símbolos."""
    t = re.sub(r"\[\[[^\]|]*\|([^\]]+)\]\]", r"\1", texto)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    return t.replace("**", "").strip(" -:.")


def _contenido(ctx):
    """Markdown del tema que aporta contenido: sin el índice de preguntas."""
    return [f for f in ctx["archivos"] if "preguntas" not in f.stem.lower()]


def titulo_y_mapa(ctx):
    lineas = ctx["leer"](ctx["principal"]).splitlines()
    titulo = next((l[2:].strip() for l in lineas if l.startswith("# ")), ctx["tema"])
    definicion = next((l.strip() for l in lineas if l.strip() and not l[0] in "#-%*[" ), "")
    mapa = "\n".join(f"- [[{ctx['ruta_boveda'](f) or f.name}|{etiqueta(f)}]]" for f in _contenido(ctx))
    return [
        ("markdown", f"# {titulo}\n\n{definicion}"),
        ("markdown", "## Mapa de conocimientos\n\nArchivos del resumen que cubre este tema:\n\n" + mapa),
    ]


def formulas(ctx):
    celdas = [("markdown", "## Teoría\n\nFórmulas del tema, cada una con su nombre.")]
    vistas = set()
    for f in _contenido(ctx):
        texto = ctx["leer"](f)
        for m in BLOQUE.finditer(texto):
            previo = [l for l in texto[: m.start()].splitlines() if l.strip()]
            nombre = next((limpiar(l) for l in reversed(previo) if "**" in l), f.stem)
            cuerpo = m.group(1).strip()
            if re.search(r"ejemplo|respuesta", nombre, re.I):
                continue
            # Un ejemplo con valores numéricos (p. ej. 0.6^2) va al notebook, no al resumen.
            if re.search(r"\d\.\d", cuerpo):
                continue
            # La misma fórmula aparece a veces dos veces en el apunte: se escribe una vez.
            clave = (nombre.lower(), re.sub(r"\s+", "", cuerpo))
            if clave in vistas:
                continue
            vistas.add(clave)
            celdas.append(("markdown", f"**{nombre}**\n\n$$\n{cuerpo}\n$$"))
    return celdas


def cuando(ctx):
    celdas = [("markdown", "## Cuándo usar cada fórmula")]
    for f in _contenido(ctx):
        for l in ctx["leer"](f).splitlines():
            if l.startswith("**Cuándo usar") or l.startswith("**Cuándo no usar"):
                celdas.append(("markdown", l))
    return celdas if len(celdas) > 1 else []  # sin reglas de uso en las notas, no hay sección
