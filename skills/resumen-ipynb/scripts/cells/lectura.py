"""Guía para leer las fórmulas (5): Símbolo | Lectura | Significado | Python."""
import json
import re
from pathlib import Path

SIMBOLO = re.compile(r"^- \$(.+?)\$:\s*(.+)$")


def construir(ctx):
    filas = []
    for f in ctx["archivos"]:
        for l in f.read_text(encoding="utf-8").splitlines():
            m = SIMBOLO.match(l.strip())
            if not m:
                continue
            simbolo, significado = m.group(1), m.group(2)
            nombre = next((e["nombre"] for e in ctx["glosario"]
                           if e["nombre"].lower() in significado.lower()), "")
            python = ctx.get("python", {}).get(simbolo, "")
            fila = f"| ${simbolo}$ | {nombre or '—'} | {significado} | {('`' + python + '`') if python else '—'} |"
            if fila not in filas:
                filas.append(fila)
    if not filas:
        return [("markdown", "## Guía para leer las fórmulas\n\nNo hay símbolos declarados en el resumen de este tema.")]
    return [("markdown", "## Guía para leer las fórmulas\n\n"
             "| Símbolo | Lectura | Significado | Python |\n|---|---|---|---|\n" + "\n".join(filas))]
