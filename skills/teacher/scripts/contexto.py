"""Lee todos los archivos de una carpeta y devuelve su texto para reunir el contexto del resumen.

Formatos: md, txt, ipynb, csv, xlsx, docx, pptx, pdf (texto con pdftotext), png, jpg, jpeg (OCR con tesseract).
Los formatos binarios antiguos (.ppt, .doc, .xls) se omiten con un motivo claro.
"""
import shutil
import subprocess
from pathlib import Path

import nbformat

FILAS_MAX = 50
IMAGENES = {".png", ".jpg", ".jpeg"}


def _tabla(filas):
    """Filas (listas de celdas) -> tabla Markdown con la primera fila como encabezado."""
    filas = [["" if c is None else str(c).replace("|", "\\|").replace("\n", " ") for c in f] for f in filas if any(c not in (None, "") for c in f)]
    if not filas:
        return ""
    ancho = max(len(f) for f in filas)
    filas = [f + [""] * (ancho - len(f)) for f in filas]
    cab = "| " + " | ".join(filas[0]) + " |\n|" + "---|" * ancho
    cuerpo = "\n".join("| " + " | ".join(f) + " |" for f in filas[1:])
    return cab + ("\n" + cuerpo if cuerpo else "")


def _md_txt(ruta):
    return ruta.read_text(encoding="utf-8", errors="replace")


def _ipynb(ruta):
    nb = nbformat.read(ruta, as_version=4)
    partes = []
    for c in nb.cells:
        if c.cell_type == "markdown":
            partes.append(c.source)
        elif c.cell_type == "code" and c.source.strip():
            partes.append("```python\n" + c.source + "\n```")
    return "\n\n".join(partes)


def _csv(ruta):
    import csv
    for enc in ("utf-8", "latin-1"):
        try:
            with open(ruta, newline="", encoding=enc) as fh:
                filas = list(csv.reader(fh))
            break
        except UnicodeDecodeError:
            continue
    extra = f"\n\n(Se muestran {FILAS_MAX} de {len(filas) - 1} filas.)" if len(filas) - 1 > FILAS_MAX else ""
    return _tabla(filas[: FILAS_MAX + 1]) + extra


def _xlsx(ruta):
    from openpyxl import load_workbook
    libro = load_workbook(ruta, read_only=True, data_only=True)
    secciones = []
    for hoja in libro.worksheets:
        filas = [list(r) for _, r in zip(range(FILAS_MAX + 1), hoja.iter_rows(values_only=True))]
        secciones.append(f"## Hoja: {hoja.title}\n\n" + _tabla(filas))
    return "\n\n".join(secciones)


def _docx(ruta):
    from docx import Document
    doc = Document(ruta)
    partes = []
    for p in doc.paragraphs:
        if not p.text.strip():
            continue
        estilo = p.style.name if p.style is not None else ""
        if estilo.lower().startswith("heading"):
            nivel = "".join(ch for ch in estilo if ch.isdigit()) or "2"
            partes.append("#" * int(nivel) + " " + p.text)
        else:
            partes.append(p.text)
    for tabla in doc.tables:
        partes.append(_tabla([[c.text for c in fila.cells] for fila in tabla.rows]))
    return "\n\n".join(partes)


def _pptx(ruta):
    from pptx import Presentation
    partes = []
    for i, diapositiva in enumerate(Presentation(ruta).slides, 1):
        textos = [sh.text_frame.text for sh in diapositiva.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
        partes.append(f"## Diapositiva {i}\n\n" + "\n\n".join(textos))
    return "\n\n".join(partes)


def _pdf(ruta):
    if not shutil.which("pdftotext"):
        raise RuntimeError("falta pdftotext (instala poppler)")
    salida = subprocess.run(["pdftotext", "-layout", str(ruta), "-"], capture_output=True, text=True)
    if salida.returncode != 0:
        raise RuntimeError(salida.stderr.strip() or "pdftotext falló")
    if not salida.stdout.strip():
        raise RuntimeError("PDF sin texto extraíble (probablemente escaneado)")
    return salida.stdout


def _imagen(ruta):
    if not shutil.which("tesseract"):
        raise RuntimeError("falta tesseract para leer el texto de la imagen")
    salida = subprocess.run(["tesseract", str(ruta), "-", "-l", "spa+eng"], capture_output=True, text=True)
    if salida.returncode != 0:
        salida = subprocess.run(["tesseract", str(ruta), "-"], capture_output=True, text=True)
    return salida.stdout.strip() or "(sin texto reconocible)"


LECTORES = {".md": _md_txt, ".txt": _md_txt, ".ipynb": _ipynb, ".csv": _csv, ".xlsx": _xlsx,
            ".docx": _docx, ".pptx": _pptx, ".pdf": _pdf}
OMITIDOS = {".ppt": "formato binario antiguo; guárdalo como .pptx", ".doc": "formato binario antiguo; guárdalo como .docx",
            ".xls": "formato binario antiguo; guárdalo como .xlsx"}


IGNORADAS = {".ipynb_checkpoints", "__pycache__", ".obsidian", ".git"}
SALIDAS = ("-resumen.md", "-ejemplos.ipynb")  # sufijos de los archivos que genera build_notebook.py


def es_fuente(ruta, raiz):
    """Archivo de la carpeta o de cualquiera de sus subcarpetas (p. ej. assets/), salvo ocultos y cachés."""
    if not ruta.is_file():
        return False
    partes = ruta.relative_to(raiz).parts
    if partes and partes[0] == "resumen":  # salida generada por esta skill, no es fuente
        return False
    if ruta.name.endswith(SALIDAS):  # resumen y ejemplos generados junto a las fuentes
        return False
    return not any(p.startswith(".") or p in IGNORADAS for p in partes)


def leer_carpeta(carpeta):
    """Lee recursivamente la carpeta y sus subcarpetas.

    Devuelve dict: notas (Path con texto legible), textos (Path -> str), imagenes (Path), omitidos (lista).
    """
    notas, textos, imagenes, omitidos = [], {}, [], []
    for ruta in sorted(p for p in Path(carpeta).rglob("*") if es_fuente(p, carpeta)):
        ext = ruta.suffix.lower()
        if ext in IMAGENES:
            imagenes.append(ruta)
            try:
                textos[ruta] = _imagen(ruta)
            except RuntimeError as e:
                omitidos.append((ruta.name, str(e)))
            continue
        if ext in OMITIDOS:
            omitidos.append((ruta.name, OMITIDOS[ext]))
            continue
        lector = LECTORES.get(ext)
        if lector is None:
            omitidos.append((ruta.name, "formato no soportado"))
            continue
        try:
            textos[ruta] = lector(ruta)
            notas.append(ruta)
        except Exception as e:  # un archivo dañado no detiene la skill
            omitidos.append((ruta.name, f"no se pudo leer: {e}"))
    return {"notas": notas, "textos": textos, "imagenes": imagenes, "omitidos": omitidos}


def _main(argv=None):
    """CLI: .venv/bin/python scripts/contexto.py <carpeta> [--volcar <dir>]

    Imprime el inventario de la carpeta. Con --volcar, escribe el texto extraído de cada
    archivo en <dir>/<nombre>.md para revisarlo sin volver a leer el original.
    """
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("carpeta", type=Path)
    p.add_argument("--volcar", type=Path)
    a = p.parse_args(argv)
    r = leer_carpeta(a.carpeta)
    print(f"Notas legibles ({len(r['notas'])}):")
    for n in r["notas"]:
        print(f"  {n.name}  ({len(r['textos'][n])} caracteres)")
    print(f"Imágenes ({len(r['imagenes'])}):")
    for i in r["imagenes"]:
        print(f"  {i.name}")
    print(f"Omitidos ({len(r['omitidos'])}):")
    for nombre, motivo in r["omitidos"]:
        print(f"  {nombre}: {motivo}")
    if a.volcar:
        a.volcar.mkdir(parents=True, exist_ok=True)
        for n in r["notas"] + r["imagenes"]:
            if n in r["textos"]:
                (a.volcar / f"{n.name}.md").write_text(r["textos"][n], encoding="utf-8")
        print(f"Texto extraído en {a.volcar}")


if __name__ == "__main__":
    _main()
