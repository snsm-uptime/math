"""Lector de GLOSSARY.md: nombre canónico, definición, _Evitar_ y _Nota_."""
import re
from pathlib import Path

ENTRADA = re.compile(r"^\*\*(.+?)\*\*:\s*$")


def leer_glosario(ruta):
    """Devuelve una lista de dicts: nombre, definicion, evitar (lista), notas (lista)."""
    entradas = []
    actual = None
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        m = ENTRADA.match(linea.strip())
        if m:
            actual = {"nombre": m.group(1).strip(), "definicion": [], "evitar": [], "notas": []}
            entradas.append(actual)
            continue
        if actual is None:
            continue
        s = linea.strip()
        if not s:
            actual = None if actual and actual["definicion"] else actual
            continue
        if s.startswith("## "):
            actual = None
        elif s.startswith("_Evitar_:"):
            actual["evitar"] += [t.strip() for t in s[len("_Evitar_:"):].split(",") if t.strip()]
        elif s.startswith("_Nota_:"):
            actual["notas"].append(s[len("_Nota_:"):].strip())
        else:
            actual["definicion"].append(s)
    for e in entradas:
        e["definicion"] = " ".join(e["definicion"])
    return entradas


def terminos_evitar(entradas):
    """Mapa alias en minúsculas -> nombre canónico."""
    return {a.lower(): e["nombre"] for e in entradas for a in e["evitar"]}
