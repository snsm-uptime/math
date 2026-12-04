"""Celdas de título y mapa (1-2), fórmulas (4) y cuándo usar (7)."""
import re

BLOQUE = re.compile(r"\$\$(.+?)\$\$", re.S)


def limpiar(texto):
    """Quita negritas, enlaces wiki y math inline para usar como nombre de celda."""
    t = re.sub(r"\[\[[^\]|]*\|([^\]]+)\]\]", r"\1", texto)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\$[^$]*\$", "", t)
    return re.sub(r"[*:.]", "", t).strip(" -")


def _contenido(ctx):
    """Markdown del tema que aporta contenido: sin el índice de preguntas."""
    return [f for f in ctx["archivos"] if "preguntas" not in f.stem.lower()]


def titulo_y_mapa(ctx):
    lineas = ctx["principal"].read_text(encoding="utf-8").splitlines()
    titulo = next((l[2:].strip() for l in lineas if l.startswith("# ")), ctx["tema"])
    definicion = next((l.strip() for l in lineas if l.strip() and not l[0] in "#-%*[" ), "")
    mapa = "\n".join(f"- [{f.stem}](./{f.name})" for f in _contenido(ctx))
    return [
        ("markdown", f"# {titulo}\n\n{definicion}"),
        ("markdown", "## Mapa de conocimientos\n\nArchivos del resumen que cubre este notebook:\n\n" + mapa),
    ]


def formulas(ctx):
    celdas = [("markdown", "## Teoría\n\nFórmulas del tema, cada una con su nombre.")]
    for f in _contenido(ctx):
        texto = f.read_text(encoding="utf-8")
        for m in BLOQUE.finditer(texto):
            previo = [l for l in texto[: m.start()].splitlines() if l.strip()]
            nombre = next((limpiar(l) for l in reversed(previo) if "**" in l), f.stem)
            if re.search(r"ejemplo|respuesta", nombre, re.I) or "$" in nombre:
                continue
            celdas.append(("markdown", f"**{nombre}**\n\n$$\n{m.group(1).strip()}\n$$"))
    return celdas


def cuando(ctx):
    celdas = [("markdown", "## Cuándo usar cada fórmula")]
    for f in _contenido(ctx):
        for l in f.read_text(encoding="utf-8").splitlines():
            if l.startswith("**Cuándo usar") or l.startswith("**Cuándo no usar"):
                celdas.append(("markdown", l))
    return celdas
