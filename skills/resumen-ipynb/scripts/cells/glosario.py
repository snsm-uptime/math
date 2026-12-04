"""Tabla de términos del tema (3) y pendientes de glosario (FR-011, FR-012)."""
import re

ETIQUETAS = {"definición", "fórmula", "lectura", "símbolos", "símbolos y términos", "ejemplo",
             "ejemplo construido", "cuándo usar", "cuándo no usar", "respuesta", "nota", "ejemplo del apunte",
             "lectura en palabras", "fórmula general", "fórmula general (sin independencia)"}


def construir(ctx):
    entradas = ctx["glosario"]
    texto = "\n".join(f.read_text(encoding="utf-8") for f in ctx["archivos"]).lower()
    filas, nombres = [], set()
    for e in entradas:
        if e["nombre"].lower() in texto or any(a.lower() in texto for a in e["evitar"]):
            nombres.add(e["nombre"].lower())
            nota = " ".join(e["notas"]) if e["notas"] else ""
            filas.append(f"| {e['nombre']} | {e['definicion']} | {nota} |")
    marcas = set()
    for f in ctx["archivos"]:
        for b in re.findall(r"\*\*([^*]+?)\*\*", f.read_text(encoding="utf-8")):
            b = b.strip()
            if b.endswith((".", ":")) or b[:1].isdigit() or b.startswith("-") or b.lower().rstrip(".: ") in ETIQUETAS or len(b) > 60:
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
