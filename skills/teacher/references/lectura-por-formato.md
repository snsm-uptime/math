# Lectura por formato

Usa estos fragmentos tal cual; son los mismos que usa `scripts/contexto.py`. No los reescribas. Para leer toda una carpeta, ejecuta el paso "Leer la carpeta" de `SKILL.md`, no estos fragmentos sueltos.

| Extensión | Herramienta | Fragmento |
|---|---|---|
| `md`, `txt` | Python | `Path(f).read_text(encoding="utf-8", errors="replace")` |
| `ipynb` | nbformat | `nb = nbformat.read(f, as_version=4)`; markdown tal cual y código en bloques ```` ```python ````; las salidas se ignoran |
| `csv` | csv (stdlib) | `csv.reader` con `utf-8`, y `latin-1` si falla; primeras 50 filas como tabla |
| `xlsx` | openpyxl | `load_workbook(f, read_only=True, data_only=True)`; cada hoja como `## Hoja: <nombre>` y tabla de 50 filas |
| `docx` | python-docx | `Document(f).paragraphs` (estilos `Heading N` como `#`) y `doc.tables` |
| `pptx` | python-pptx | `Presentation(f).slides`; texto de cada `shape.text_frame`, con `## Diapositiva N` |
| `pdf` | pdftotext (poppler) | `pdftotext -layout f -`; si sale vacío, es escaneado y se omite |
| `png`, `jpg`, `jpeg` | tesseract (OCR) | `tesseract f - -l spa+eng`; si falla, `tesseract f -` |
| `ppt`, `doc`, `xls` | ninguna | se omiten con el motivo "guárdalo como .pptx/.docx/.xlsx" |

## Fragmentos

**md / txt**
```python
from pathlib import Path
texto = Path(f).read_text(encoding="utf-8", errors="replace")
```

**ipynb**
```python
import nbformat
nb = nbformat.read(f, as_version=4)
partes = [c.source if c.cell_type == "markdown" else "```python\n" + c.source + "\n```"
          for c in nb.cells if c.source.strip()]
texto = "\n\n".join(partes)
```

**csv**
```python
import csv
with open(f, newline="", encoding="utf-8") as fh:   # latin-1 si falla
    filas = list(csv.reader(fh))[:51]
```

**xlsx**
```python
from openpyxl import load_workbook
libro = load_workbook(f, read_only=True, data_only=True)
for hoja in libro.worksheets:
    filas = [list(r) for _, r in zip(range(51), hoja.iter_rows(values_only=True))]
```

**docx**
```python
from docx import Document
doc = Document(f)
parrafos = [p.text for p in doc.paragraphs if p.text.strip()]
tablas = [[[c.text for c in fila.cells] for fila in t.rows] for t in doc.tables]
```

**pptx**
```python
from pptx import Presentation
for i, diap in enumerate(Presentation(f).slides, 1):
    textos = [sh.text_frame.text for sh in diap.shapes if sh.has_text_frame]
```

**pdf**
```python
import subprocess
texto = subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout
```

**imagen (OCR)**
```python
import subprocess
texto = subprocess.run(["tesseract", f, "-", "-l", "spa+eng"], capture_output=True, text=True).stdout
```

## Probar la lectura de una carpeta

```bash
.venv/bin/python skills/teacher/scripts/contexto.py <carpeta> --volcar <scratch>/texto
```

Imprime el inventario y, con `--volcar`, escribe el texto extraído de cada archivo para revisarlo.
