#!/usr/bin/env python3
"""Crea y mantiene las notas de término de <carpeta>/resumen/glosario/.

Uso: glosario_notas.py <carpeta>/resumen --seccion "<sección de GLOSSARY.md>" [--seccion ...]

- Por cada término de las secciones crea NN-<slug>.md si no existe: frontmatter, definición
  tomada de GLOSSARY.md y el resto de secciones marcadas <!-- completar --> para el agente.
- Si la nota ya existe, sólo reescribe su sección "## Aparece en", calculada a partir de los
  enlaces [[resumen/glosario/<nota>]] de los segmentos.
- Reescribe glosario/00-indice.md, agrupado por sección.

No edita GLOSSARY.md: un término nuevo se añade antes con harness:domain-modeling.
Códigos de salida: 0 bien, 2 carpeta o sección inexistente.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parents[2]
GLOSARIO = RAIZ / "GLOSSARY.md"
PENDIENTE = "<!-- completar -->"
SECCIONES = ["Fórmula", "Cómo se lee", "Ejemplo", "Cuándo usar", "Cuándo no usar", "Ver también"]


def slug(nombre):
    """'Regularización L1 (Lasso)' -> 'regularizacion-l1'. Sin tildes y sin el paréntesis final."""
    base = re.sub(r"\s*\([^)]*\)\s*$", "", nombre)
    base = unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")


def terminos_por_seccion(ruta):
    """[(seccion, nombre, definicion)] en el orden de GLOSSARY.md."""
    salida, seccion, actual = [], None, None
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        s = linea.strip()
        if s.startswith("## "):
            seccion, actual = s[3:].strip(), None
            continue
        m = re.match(r"^\*\*(.+?)\*\*:\s*$", s)
        if m:
            actual = [seccion, m.group(1).strip(), []]
            salida.append(actual)
            continue
        if actual is None or not s:
            actual = None if s == "" and actual and actual[2] else actual
            continue
        if not s.startswith("_"):
            actual[2].append(s)
    return [(sec, nom, " ".join(d)) for sec, nom, d in salida]


def titulo_segmento(seg):
    """'01-regresion-lineal' -> '01 Regresión lineal' a partir del H1 de su nota de carpeta."""
    nota = seg / f"{seg.name}.md"
    h1 = next((l[2:] for l in nota.read_text(encoding="utf-8").splitlines() if l.startswith("# ")), seg.name) \
        if nota.is_file() else seg.name
    numero = seg.name.split("-", 1)[0]
    return f"{numero} {h1.split(':')[0].strip()}"


def aparece_en(resumen, stem):
    destino = f"resumen/glosario/{stem}"
    segs = []
    for seg in sorted(d for d in resumen.iterdir() if d.is_dir() and d.name != "glosario"):
        if any(destino + "|" in t or destino + "\\|" in t or destino + "]]" in t
               for t in (p.read_text(encoding="utf-8") for p in seg.glob("*.md"))):
            segs.append(f"- [[resumen/{seg.name}/{seg.name}|{titulo_segmento(seg)}]]")
    return "\n".join(segs) or "- (todavía no se enlaza desde ningún segmento)"


def esqueleto(seccion, nombre, definicion):
    cuerpo = "\n\n".join(f"## {s}\n\n{PENDIENTE}" for s in SECCIONES)
    return (f'---\naliases: ["{nombre}"]\ncategoria: "{seccion}"\n---\n# {nombre}\n\n'
            f"**Categoría:** {seccion}\n\n## Definición\n\n{definicion}\n\n{cuerpo}\n\n## Aparece en\n\n")


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("resumen", type=Path)
    p.add_argument("--seccion", action="append", required=True)
    a = p.parse_args(argv)
    resumen = a.resumen.resolve()
    if not resumen.is_dir():
        print(f"No existe {resumen}", file=sys.stderr)
        return 2
    todos = terminos_por_seccion(GLOSARIO)
    faltan = [s for s in a.seccion if s not in {t[0] for t in todos}]
    if faltan:
        print(f"Secciones inexistentes en GLOSSARY.md: {faltan}", file=sys.stderr)
        return 2
    terminos = [t for t in todos if t[0] in a.seccion]
    carpeta = resumen / "glosario"
    carpeta.mkdir(exist_ok=True)
    existentes = {re.sub(r"^\d+-", "", f.stem): f for f in carpeta.glob("[0-9]*.md") if not f.stem.startswith("00-")}
    indice = {}
    for n, (seccion, nombre, definicion) in enumerate(terminos, start=1):
        s = slug(nombre)
        ruta = existentes.get(s) or carpeta / f"{n:02d}-{s}.md"
        texto = ruta.read_text(encoding="utf-8") if ruta.exists() else esqueleto(seccion, nombre, definicion)
        apariciones = aparece_en(resumen, ruta.stem)
        texto = re.sub(r"## Aparece en\n.*\Z", f"## Aparece en\n\n{apariciones}\n", texto, flags=re.S)
        ruta.write_text(texto, encoding="utf-8")
        indice.setdefault(seccion, []).append(f"- [[resumen/glosario/{ruta.stem}|{nombre}]]")
        print(ruta.relative_to(resumen.parent))
    partes = ["# Glosario de conceptos\n\nUna nota por cada término de GLOSSARY.md que usa este tema, con su "
              "definición, fórmula, ejemplo y criterio de uso. Cada término del resumen enlaza a su nota."]
    partes += [f"## {sec}\n\n" + "\n".join(lineas) for sec, lineas in indice.items()]
    (carpeta / "00-indice.md").write_text("\n\n".join(partes) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
