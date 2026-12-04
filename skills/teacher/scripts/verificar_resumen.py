#!/usr/bin/env python3
"""Comprueba que un resumen segmentado sigue references/estructura-resumen.md.

Uso: verificar_resumen.py <carpeta>/resumen

Imprime los errores (rompen la estructura) y los avisos (se apartan del modelo).
Códigos de salida: 0 sin errores, 1 con errores, 2 la carpeta no existe.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parents[2]
sys.path.insert(0, str(HERE))
from glosario import leer_glosario, terminos_evitar  # noqa: E402

ENLACE = re.compile(r"\[\[([^\]|\\\n]+)(?:\\?\|[^\]\n]*)?\]\]")
WAYPOINT = re.compile(r"%% Begin Waypoint %%(.*?)%% End Waypoint %%", re.S)
SOPORTE = ("00-leeme", "glosario")
LETRA = "A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9"
CITA = ("en el material", "el apunte", "_Evitar_")  # líneas que citan el material: pueden nombrar un alias


def notas(carpeta):
    return sorted(p for p in carpeta.glob("*.md") if not p.name.startswith("."))


def es_soporte(seg):
    """Segmentos sin preguntas propias: leeme, glosario, notación, discrepancias, comprobación final."""
    n = seg.name
    return n in SOPORTE or any(k in n for k in ("notacion", "discrepancias", "comprobacion"))


def resolver(objetivo, resumen):
    """Un enlace [[resumen/x/y]] se resuelve desde la carpeta del tema; uno sin barra, por nombre."""
    objetivo = objetivo.strip()
    nombre = objetivo if objetivo.endswith((".md", ".ipynb", ".png", ".jpg", ".jpeg", ".pdf")) else objetivo + ".md"
    if "/" in objetivo:
        return (resumen.parent / nombre).is_file()
    return any(resumen.rglob(nombre))


def sin_codigo(texto):
    texto = re.sub(r"```.*?```", " ", texto, flags=re.S)
    texto = re.sub(r"^---\n.*?\n---\n", "", texto, flags=re.S)  # frontmatter con aliases
    texto = re.sub(r"\[\[[^\]|\n]*?(?:\\?\|([^\]\n]*))?\]\]", r" \1 ", texto)  # destino de enlace: es un nombre de archivo
    return re.sub(r"`[^`\n]*`", " ", texto)


def verificar(resumen, glosario):
    errores, avisos = [], []
    rel = lambda p: p.relative_to(resumen).as_posix()  # noqa: E731
    for requerido in ("00-leeme/00-leeme.md", "glosario/00-indice.md"):
        if not (resumen / requerido).is_file():
            errores.append(f"falta {requerido}")

    for seg in sorted(d for d in resumen.iterdir() if d.is_dir() and not d.name.startswith(".")):
        if seg.name == "glosario":
            continue
        carpeta = seg / f"{seg.name}.md"
        hijas = [p for p in notas(seg) if p != carpeta]
        if not carpeta.is_file():
            errores.append(f"{seg.name}/: falta la nota de carpeta {seg.name}.md")
        else:
            m = WAYPOINT.search(carpeta.read_text(encoding="utf-8"))
            if not m:
                avisos.append(f"{rel(carpeta)}: sin bloque Waypoint")
            else:
                listadas = re.findall(r"\[\[([^\]|]+)", m.group(1))
                esperadas = [p.stem for p in hijas]
                if sorted(listadas) != sorted(esperadas):
                    errores.append(f"{rel(carpeta)}: el Waypoint lista {listadas}, la carpeta tiene {esperadas}")
        if es_soporte(seg):
            continue
        preguntas = [p for p in hijas if "preguntas" in p.stem]
        if not preguntas:
            errores.append(f"{seg.name}/: falta la nota de preguntas de validación")
        elif preguntas[0].read_text(encoding="utf-8").count("<details>") < 3:
            errores.append(f"{rel(preguntas[0])}: menos de tres preguntas con respuesta oculta")
        for nota in hijas:
            if nota in preguntas:
                continue
            t = nota.read_text(encoding="utf-8")
            if "**Definición" not in t or "**Cuándo usar" not in t:
                avisos.append(f"{rel(nota)}: sin **Definición** o sin **Cuándo usar**")

    # Un alias que forma parte del nombre canónico (FP en "Falso positivo (FP)") no es un término a evitar.
    evitar = {a: c for a, c in terminos_evitar(glosario).items()
              if not re.search(rf"(?<![{LETRA}]){re.escape(a)}(?![{LETRA}])", c, re.I)}
    for nota in sorted(resumen.rglob("*.md")):
        t = nota.read_text(encoding="utf-8")
        for objetivo in ENLACE.findall(t):
            if not resolver(objetivo, resumen):
                errores.append(f"{rel(nota)}: enlace roto [[{objetivo}]]")
        if t.count("$$") % 2:
            errores.append(f"{rel(nota)}: un bloque $$ sin cerrar")
        if any(not bloque.strip() for bloque in t.split("$$")[1::2]):
            errores.append(f"{rel(nota)}: fórmula vacía")
        if "<!-- completar -->" in t:
            errores.append(f"{rel(nota)}: quedan secciones por completar")
        if "discrepancias" in nota.parent.name:
            continue
        for linea in sin_codigo(t).splitlines():
            if any(k.lower() in linea.lower() for k in CITA):
                continue
            for alias, canonico in evitar.items():
                if re.search(rf"(?<![{LETRA}]){re.escape(alias)}(?![{LETRA}])", linea, re.I):
                    errores.append(f"{rel(nota)}: '{alias}' fuera de discrepancias (usar '{canonico}')")
    return errores, avisos


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    resumen = Path(argv[0]).resolve()
    if not resumen.is_dir():
        print(f"No existe {resumen}", file=sys.stderr)
        return 2
    errores, avisos = verificar(resumen, leer_glosario(RAIZ / "GLOSSARY.md"))
    for a in avisos:
        print(f"AVISO  {a}")
    for e in errores:
        print(f"ERROR  {e}")
    print(f"{len(errores)} errores, {len(avisos)} avisos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
