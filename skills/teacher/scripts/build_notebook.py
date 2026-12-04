#!/usr/bin/env python3
"""Construye el notebook de un tema de resumen (nbformat 4).

Uso: build_notebook.py <tema> [--slug S] [--overwrite] [--salida-dir D]

Códigos de salida:
  0  notebook escrito
  2  tema no existe (lista los temas válidos, no crea archivos)
  3  el notebook ya existe y no se pasó --overwrite (la skill debe preguntar)
"""
import argparse
import json
import sys
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parents[2]
sys.path.insert(0, str(HERE))

from cells import glosario as c_glosario  # noqa: E402
from cells import lectura as c_lectura  # noqa: E402
from cells import pandas_ejemplo as c_pandas  # noqa: E402
from cells import teoria as c_teoria  # noqa: E402
from cells import validacion as c_validacion  # noqa: E402
from glosario import leer_glosario  # noqa: E402

RESUMEN = RAIZ / "3-probabilidad-estadistica" / "resumen"
EJEMPLOS = HERE.parent / "ejemplos"
GLOSARIO = RAIZ / "GLOSSARY.md"

# Orden de celdas del contrato (contracts/skill-interface.md).
ORDEN = [
    c_teoria.titulo_y_mapa,  # 1, 2
    c_glosario.construir,    # 3
    c_teoria.formulas,       # 4
    c_lectura.construir,     # 5
    c_pandas.construir,      # 6
    c_teoria.cuando,         # 7
    c_validacion.construir,  # 8
]


def temas_validos():
    return sorted(p.name for p in RESUMEN.iterdir() if p.is_dir() and p.name != "glosario")


def contexto(tema_dir, tema, glosario):
    archivos = sorted(tema_dir.glob("*.md"))
    principal = tema_dir / f"{tema}.md"
    if not principal.exists():
        principal = archivos[0]
    python = {}
    ej = EJEMPLOS / f"{tema}.json"
    if ej.exists():
        python = json.loads(ej.read_text(encoding="utf-8")).get("python", {})
    return {"tema": tema, "archivos": archivos, "principal": principal,
            "glosario": glosario, "ejemplos_dir": EJEMPLOS, "python": python}


LIMITE_NOTAS = 5  # más de este número de notas de contenido -> subcarpeta propia


def salida_por_defecto(tema_dir, slug):
    """Carpeta de salida: el tema, o una subcarpeta con el slug si el tema es grande."""
    notas = [f for f in tema_dir.glob("*.md") if "preguntas" not in f.stem.lower()]
    return tema_dir / slug if len(notas) > LIMITE_NOTAS else tema_dir


def slug_por_defecto(tema):
    partes = tema.split("-", 1)
    return partes[1] if len(partes) == 2 and partes[0].isdigit() else tema


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("tema")
    p.add_argument("--slug")
    p.add_argument("--overwrite", action="store_true")
    p.add_argument("--salida-dir", type=Path)
    a = p.parse_args(argv)

    tema_dir = RESUMEN / a.tema
    if not tema_dir.is_dir():
        print(f"Tema no existe: {a.tema}. Temas válidos:", file=sys.stderr)
        for t in temas_validos():
            print(f"  {t}", file=sys.stderr)
        return 2

    slug = a.slug or slug_por_defecto(a.tema)
    salida_dir = a.salida_dir or salida_por_defecto(tema_dir, slug)
    destino = salida_dir / f"{slug}.ipynb"
    if destino.exists() and not a.overwrite:
        print(f"Ya existe {destino}. Pregunta al lector antes de usar --overwrite.", file=sys.stderr)
        return 3

    glosario = leer_glosario(GLOSARIO)
    ctx = contexto(tema_dir, a.tema, glosario)
    celdas = []
    for constructor in ORDEN:
        for tipo, fuente in constructor(ctx):
            celdas.append(new_markdown_cell(fuente) if tipo == "markdown" else new_code_cell(fuente))

    nb = new_notebook(cells=celdas, metadata={
        "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
        "language_info": {"name": "python"},
    })
    nbformat.validate(nb)
    salida_dir.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, destino)
    print(destino)
    return 0


if __name__ == "__main__":
    sys.exit(main())
