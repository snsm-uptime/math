#!/usr/bin/env bash
# Prueba de humo: genera el notebook de 02-reglas-y-bayes en un directorio temporal,
# lo ejecuta y falla si aparece un término de _Evitar_ fuera de una nota (SC-001, SC-003).
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
PY="$RAIZ/.venv/bin/python"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

"$PY" "$RAIZ/skills/resumen-ipynb/scripts/build_notebook.py" 02-reglas-y-bayes --slug smoke --salida-dir "$TMP" >/dev/null
"$RAIZ/skills/resumen-ipynb/scripts/execute_check.sh" "$TMP/smoke.ipynb"

"$PY" - "$RAIZ/GLOSSARY.md" "$TMP/smoke.ipynb" <<'PYEOF'
import json, re, sys
sys.path.insert(0, sys.argv[1].rsplit("/", 1)[0] + "/skills/resumen-ipynb/scripts")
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
