#!/usr/bin/env bash
# Ejecuta un notebook con nbconvert usando el Python de .venv. Falla si alguna celda falla.
set -euo pipefail
if [ $# -ne 1 ]; then echo "Uso: execute_check.sh <notebook.ipynb>" >&2; exit 2; fi
RAIZ="$(cd "$(dirname "$0")/../../.." && pwd)"
PY="$RAIZ/.venv/bin/python"
[ -x "$PY" ] || { echo "Falta .venv: source .venv/bin/activate o crea el entorno." >&2; exit 2; }
NB="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
if "$PY" -m nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=python3 \
     --output-dir "$TMP" --output "check.ipynb" "$NB" >"$TMP/log.txt" 2>&1; then
  echo "OK: $NB ejecuta sin errores"
else
  echo "FALLIDO: $NB" >&2
  cat "$TMP/log.txt" >&2
  exit 1
fi
