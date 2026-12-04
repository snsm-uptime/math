"""Tabla de términos del tema (3) y pendientes de glosario (FR-011, FR-012)."""
import re

ETIQUETAS = {"definición", "fórmula", "lectura", "símbolos", "símbolos y términos", "ejemplo",
             "ejemplo construido", "cuándo usar", "cuándo no usar", "respuesta", "nota", "ejemplo del apunte",
             "lectura en palabras", "fórmula general", "fórmula general (sin independencia)",
             "ejercicio", "pista", "pregunta", "instrucciones", "izquierda", "derecha", "centro"}
STOPWORDS = {"a", "al", "de", "del", "el", "la", "los", "las", "en", "por", "con", "sin", "que", "y", "o", "este", "esta"}


def construir(ctx):
    entradas = ctx["glosario"]
    texto = "\n".join(ctx["leer"](f) for f in ctx["archivos"]).lower()
    # Texto del tema sin tablas y sin frases enteras en negrita (las negritas largas son encabezados de fórmula).
    prosa = " ".join(
        re.sub(r"\*\*[^*]{60,}?\*\*", " ", l).lower()
        for f in ctx["archivos"] for l in ctx["leer"](f).splitlines() if not l.lstrip().startswith("|"))
    filas, nombres = [], set()
    for e in entradas:
        if re.search(r"(?<!\w)" + re.escape(e["nombre"].lower()) + r"(?!\w)", prosa) or \
           any(re.search(r"(?<!\w)" + re.escape(a.lower()) + r"(?!\w)", prosa) for a in e["evitar"]):
            nombres.add(e["nombre"].lower())
            nota = " ".join(e["notas"]) if e["notas"] else ""
            filas.append(f"| {e['nombre']} | {e['definicion']} | {nota} |")
    marcas = set()
    for f in ctx["archivos"]:
        # Un término pendiente es la negrita que abre la línea (encabezado); las demás negritas de esa
        # línea, de tablas o de frases son énfasis del texto ("más disminuye" no es un término).
        aperturas = (re.match(r"\s*\*\*([^*]+?)\*\*", l) for l in ctx["leer"](f).splitlines())
        for b in (m.group(1) for m in aperturas if m):
            b = b.strip()
            if b.endswith((".", ":")) or b[:1].isdigit() or b.startswith("-") or b.lower().rstrip(".: ") in ETIQUETAS or len(b) > 60:
                continue
            # Un término es un sintagma corto; una frase entera en negrita no es un término.
            if len(b.split()) > 4 or b.split()[0].lower() in STOPWORDS or any(c in b for c in "=→()"):
                continue
            if b.lower() not in nombres and not any(b.lower() == a.lower() for e in entradas for a in e["evitar"]):
                marcas.add(b)
    celdas = [("markdown", "## Glosario del tema\n\nTérminos canónicos de `GLOSSARY.md`. "
               "Los alias que el apunte usa aparecen sólo en la columna de notas.\n\n"
               "| Término | Definición | Nota |\n|---|---|---|\n" + "\n".join(filas))]
    if marcas:
        lista = "\n".join(f"- {m}: término pendiente de glosario" for m in sorted(marcas))
        celdas.append(("markdown", "**Términos sin definir en el glosario:**\n\n" + lista))
    return celdas
