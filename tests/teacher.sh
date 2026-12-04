#!/usr/bin/env bash
# Prueba de humo: genera el notebook de 02-reglas-y-bayes en un directorio temporal,
# lo ejecuta y falla si aparece un término de _Evitar_ fuera de una nota (SC-001, SC-003).
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
PY="$RAIZ/.venv/bin/python"
TEMA_DIR="$(find "$RAIZ" -type d -path '*/resumen/02-reglas-y-bayes' -not -path '*/.venv/*' | head -1)"
TMP="$(dirname "$TEMA_DIR")/_pruebas-teacher"

# El resumen segmentado de referencia cumple references/estructura-resumen.md
# (antes de crear $TMP, que vive dentro de ese resumen).
"$PY" "$RAIZ/skills/teacher/scripts/verificar_resumen.py" "$(dirname "$TEMA_DIR")" | tail -1

trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP"

"$PY" "$RAIZ/skills/teacher/scripts/build_notebook.py" 02-reglas-y-bayes --slug smoke --salida-dir "$TMP" >/dev/null
"$RAIZ/skills/teacher/scripts/execute_check.sh" "$TMP/smoke-ejemplos.ipynb"

"$PY" - "$RAIZ/GLOSSARY.md" "$TMP/smoke-ejemplos.ipynb" <<'PYEOF'
import json, re, sys
sys.path.insert(0, sys.argv[1].rsplit("/", 1)[0] + "/skills/teacher/scripts")
from glosario import leer_glosario, terminos_evitar
evitar = terminos_evitar(leer_glosario(sys.argv[1]))
nb = json.load(open(sys.argv[2], encoding="utf-8"))
fallos = []
for celda in nb["cells"]:
    for linea in "".join(celda["source"]).splitlines():
        if linea.startswith("|") or re.search(r"alias|nota", linea, re.I):
            continue  # tabla del glosario y notas: ahí se nombran los alias
        for alias, canonico in evitar.items():
            if re.search(r"(?<![\wÁÉÍÓÚáéíóúñ])" + re.escape(alias) + r"(?![\wÁÉÍÓÚáéíóúñ])", linea, re.I):
                fallos.append(f"'{alias}' (usar '{canonico}'): {linea.strip()[:80]}")
if fallos:
    print("Términos de _Evitar_ fuera de una nota:", *fallos, sep="\n  ")
    sys.exit(1)
print("OK: sin términos de _Evitar_ fuera de notas")
PYEOF

# Flujo segmentado: --solo-ejemplos escribe sólo el notebook, dentro del segmento.
SEG="$TMP/resumen/99-smoke"
mkdir -p "$SEG"
cp "$TEMA_DIR"/*.md "$SEG/"
cp "$RAIZ/skills/teacher/ejemplos/02-reglas-y-bayes.json" "$RAIZ/skills/teacher/ejemplos/99-smoke.json"
trap 'rm -rf "$TMP" "$RAIZ/skills/teacher/ejemplos/99-smoke.json"' EXIT
"$PY" "$RAIZ/skills/teacher/scripts/build_notebook.py" "$SEG" --solo-ejemplos >/dev/null
test -f "$SEG/smoke-ejemplos.ipynb" && ! ls "$SEG"/*-resumen.md >/dev/null 2>&1
"$RAIZ/skills/teacher/scripts/execute_check.sh" "$SEG/smoke-ejemplos.ipynb"

# glosario_notas.py: crea esqueletos con definición y "Aparece en", y el índice.
"$PY" "$RAIZ/skills/teacher/scripts/glosario_notas.py" "$TMP/resumen" --seccion "Modelos de machine learning" >/dev/null
grep -q "Medida de la mezcla de clases" "$TMP/resumen/glosario/01-impureza-de-gini.md"
grep -q "resumen/glosario/01-impureza-de-gini" "$TMP/resumen/glosario/00-indice.md"
echo "OK: flujo segmentado"
