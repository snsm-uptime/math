#!/usr/bin/env python3
"""Construye el notebook de un tema de resumen (nbformat 4).

Uso: build_notebook.py <carpeta> [--slug S] [--overwrite] [--salida-dir D]

<carpeta> es un nombre de tema bajo cualquier carpeta resumen/ del repositorio o cualquier
ruta a una carpeta con notas .md; la salida se genera con el contenido que ya tiene.

Salidas (en la carpeta de salida):
  <slug>-resumen.md     resumen en markdown: teoría, glosario, símbolos, cuándo usar, preguntas
  <slug>-ejemplos.ipynb notebook ejecutable con el código del ejemplo (sólo si hay ejemplo)

Códigos de salida:
  0  salidas escritas
  2  carpeta no existe (lista los temas válidos, no crea archivos)
  3  alguna salida ya existe y no se pasó --overwrite (la skill debe preguntar)
  4  la salida queda fuera de resumen/
"""
import argparse
import re
import json
import sys
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parents[2]
sys.path.insert(0, str(HERE))

from cells import glosario as c_glosario  # noqa: E402
from cells import material as c_material  # noqa: E402
from contexto import LECTORES, leer_carpeta  # noqa: E402
from cells import lectura as c_lectura  # noqa: E402
from cells import pandas_ejemplo as c_pandas  # noqa: E402
from cells import teoria as c_teoria  # noqa: E402
from cells import validacion as c_validacion  # noqa: E402
from glosario import leer_glosario  # noqa: E402

EJEMPLOS = HERE.parent / "ejemplos"
GLOSARIO = RAIZ / "GLOSSARY.md"

# Orden de celdas del contrato (contracts/skill-interface.md).
ORDEN = [
    c_teoria.titulo_y_mapa,  # 1, 2
    c_material.construir,    # material de apoyo (imágenes y omitidos)
    c_glosario.construir,    # 3
    c_teoria.formulas,       # 4
    c_lectura.construir,     # 5
    c_pandas.construir,      # 6
    c_teoria.cuando,         # 7
    c_validacion.construir,  # 8
]


def carpetas_resumen():
    """Todas las carpetas resumen/ del repositorio (ruta genérica desde la raíz, sin ocultos ni .venv)."""
    return sorted(
        p for p in RAIZ.rglob("resumen")
        if p.is_dir() and not any(x.startswith(".") or x == "node_modules" for x in p.relative_to(RAIZ).parts)
    )


def temas_validos():
    return sorted({t.name for r in carpetas_resumen() for t in r.iterdir() if t.is_dir() and t.name != "glosario"})


def resolver_tema(nombre):
    """Carpeta de un tema por su nombre, buscada en cualquier carpeta resumen/ del repositorio."""
    for r in carpetas_resumen():
        if (r / nombre).is_dir():
            return r / nombre
    return None


def contexto(tema_dir, tema, glosario):
    lectura = leer_carpeta(tema_dir)
    notas = lectura["notas"]
    if not notas:
        raise SystemExit(f"La carpeta {tema_dir} no tiene archivos con texto legible")
    principal = next((n for n in notas if n.stem == tema), notas[0])
    textos = lectura["textos"]
    python = {}
    ej = EJEMPLOS / f"{tema}.json"
    if ej.exists():
        python = json.loads(ej.read_text(encoding="utf-8")).get("python", {})
    return {"tema": tema, "archivos": notas, "principal": principal, "imagenes": lectura["imagenes"],
            "omitidos": lectura["omitidos"], "textos": textos, "leer": lambda f: textos[f],
            "glosario": glosario, "ejemplos_dir": EJEMPLOS, "python": python, "vault": VAULT,
            "ruta_boveda": ruta_en_boveda}


LIMITE_NOTAS = 5  # más de este número de notas -> subcarpeta con el slug


def raiz_resumen(tema_dir):
    """La carpeta resumen/ que recibe la salida: la que contiene el tema, o <carpeta>/resumen/."""
    return tema_dir.parent if tema_dir.parent.name == "resumen" else tema_dir / "resumen"


def base_salida(tema_dir):
    """Carpeta padre de la salida: resumen/<tema>/ si el tema ya vive en un resumen/, si no <carpeta>/resumen/."""
    if tema_dir.parent.name == "resumen":
        return tema_dir.parent / tema_dir.name
    return raiz_resumen(tema_dir)


def salida_por_defecto(tema_dir, slug):
    """Carpeta de salida, con subcarpeta <slug> si el tema tiene muchas notas."""
    notas = [f for f in tema_dir.rglob("*") if f.is_file() and f.suffix.lower() in LECTORES and "preguntas" not in f.stem.lower()]
    base = base_salida(tema_dir)
    return base / slug if len(notas) > LIMITE_NOTAS else base


VAULT = RAIZ  # la raíz del repositorio es la bóveda de Obsidian


def ruta_en_boveda(ruta):
    """Ruta relativa a la bóveda, o None si la nota está fuera de ella."""
    try:
        return Path(ruta).resolve().relative_to(VAULT.resolve()).as_posix()
    except ValueError:
        return None


def _destino_obsidian(objetivo, tema_dir):
    """Ruta relativa a la bóveda de un archivo .md existente, o None."""
    nombre = objetivo if Path(objetivo).suffix else objetivo + ".md"
    for base in (VAULT, tema_dir):
        candidato = base / nombre
        if candidato.is_file():
            return ruta_en_boveda(candidato) or candidato.name
    encontrados = list(tema_dir.rglob(Path(nombre).name)) if tema_dir.is_dir() else []
    return ruta_en_boveda(encontrados[0]) or encontrados[0].name if encontrados else None


def enlaces_obsidian(texto, tema_dir):
    """Todo enlace a un archivo queda como [[ruta|etiqueta]] de Obsidian, sin excepciones.

    Si la nota existe en la bóveda, la ruta es relativa a ella; si existe en la carpeta
    de entrada pero fuera de la bóveda, se usa su nombre de archivo, que Obsidian resuelve
    por nombre. Si no existe, se conserva el destino escrito.
    """
    def sustituir(m):
        objetivo, etiqueta = m.group(1).strip(), (m.group(2) or "").strip()
        ruta = _destino_obsidian(objetivo, tema_dir)
        if ruta is None:
            ruta = objetivo if Path(objetivo).suffix else objetivo + ".md"
        return f"[[{ruta}|{etiqueta or Path(ruta).stem}]]"
    return re.sub(r"\[\[([^\]|\n]+)(?:\|([^\]\n]*))?\]\]", sustituir, texto)


def slug_por_defecto(tema):
    partes = tema.split("-", 1)
    return partes[1] if len(partes) == 2 and partes[0].isdigit() else tema


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("tema")
    p.add_argument("--slug")
    p.add_argument("--overwrite", action="store_true")
    p.add_argument("--salida-dir", type=Path)
    p.add_argument("--solo-ejemplos", action="store_true",
                   help="sólo el notebook, dentro de la carpeta del segmento (flujo segmentado)")
    a = p.parse_args(argv)

    entrada = Path(a.tema)
    tema_dir = entrada if entrada.is_absolute() or entrada.is_dir() else resolver_tema(a.tema)
    if tema_dir is None or not tema_dir.is_dir():
        print(f"Carpeta no existe: {a.tema}. Temas válidos:", file=sys.stderr)
        for t in temas_validos():
            print(f"  {t}", file=sys.stderr)
        return 2
    tema_dir = tema_dir.resolve()
    tema = tema_dir.name

    slug = a.slug or slug_por_defecto(tema)
    if a.solo_ejemplos and tema_dir.parent.name != "resumen":
        print("--solo-ejemplos recibe un segmento de resumen/ (resumen/NN-<segmento>).", file=sys.stderr)
        return 4
    salida_dir = a.salida_dir or (tema_dir if a.solo_ejemplos else salida_por_defecto(tema_dir, slug))
    permitida = raiz_resumen(tema_dir).resolve()
    if permitida not in salida_dir.resolve().parents and salida_dir.resolve() != permitida:
        print(f"La salida debe quedar dentro de {permitida}.", file=sys.stderr)
        return 4
    destino_md = salida_dir / f"{slug}-resumen.md"
    destino_nb = salida_dir / f"{slug}-ejemplos.ipynb"
    existentes = [d for d in ((destino_nb,) if a.solo_ejemplos else (destino_md, destino_nb)) if d.exists()]
    if existentes and not a.overwrite:
        print(f"Ya existe {existentes[0]}. Pregunta al lector antes de usar --overwrite.", file=sys.stderr)
        return 3

    glosario = leer_glosario(GLOSARIO)
    ctx = contexto(tema_dir, tema, glosario)
    # El resumen en markdown lleva el texto; el código ejecutable va sólo al notebook de ejemplos.
    partes_md, codigo, apuntado = [], [], False
    for constructor in ORDEN:
        for tipo, fuente in constructor(ctx):
            if tipo == "markdown":
                partes_md.append(enlaces_obsidian(fuente, tema_dir))
            else:
                codigo.append(fuente)
                if not apuntado:
                    ruta = ctx["ruta_boveda"](destino_nb) or destino_nb.name
                    partes_md.append(f"Código ejecutable para probar cada fórmula: [[{ruta}|{destino_nb.stem}]].")
                    apuntado = True

    salida_dir.mkdir(parents=True, exist_ok=True)
    if a.solo_ejemplos:
        teoria = f"El resumen teórico está en las notas de `{tema}/`."
    else:
        destino_md.write_text("\n\n".join(partes_md) + "\n", encoding="utf-8")
        print(destino_md)
        teoria = f"El resumen teórico está en `{destino_md.name}`."
    if codigo:
        celdas = [new_markdown_cell(f"# Ejemplos ejecutables: {tema}\n\nEjecuta las celdas en orden. {teoria}")]
        celdas += [new_code_cell(c) for c in codigo]
        nb = new_notebook(cells=celdas, metadata={
            "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
            "language_info": {"name": "python"},
        })
        nbformat.validate(nb)
        nbformat.write(nb, destino_nb)
        print(destino_nb)
    else:
        print(f"Sin ejemplo ejecutable: no se escribe {destino_nb.name}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
