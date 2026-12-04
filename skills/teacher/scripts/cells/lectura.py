"""Guía para leer las fórmulas (5): Símbolo | Lectura | Significado | Python."""
import json
import re
from pathlib import Path

SIMBOLO = re.compile(r"^- \$(.+?)\$:\s*(.+)$")


def construir(ctx):
    filas = []
    for f in ctx["archivos"]:
        for l in ctx["leer"](f).splitlines():
            m = SIMBOLO.match(l.strip())
            if not m:
                continue
            simbolo, significado = m.group(1), m.group(2)
            # Sólo se nombra el término si la lectura empieza por él; mencionarlo dentro no basta.
            nombre = next((e["nombre"] for e in ctx["glosario"]
                           if significado.lower().startswith(e["nombre"].lower())), "")
            python = ctx.get("python", {}).get(simbolo, "")
            fila = f"| ${simbolo}$ | {nombre or '—'} | {significado} | {('`' + python + '`') if python else '—'} |"
            if fila not in filas:
                filas.append(fila)
    if not filas:
        return [("markdown", "## Guía para leer las fórmulas\n\nNo hay símbolos declarados en el resumen de este tema.")]
    return [("markdown", "## Guía para leer las fórmulas\n\n"
             "| Símbolo | Lectura | Significado | Python |\n|---|---|---|---|\n" + "\n".join(filas))]
