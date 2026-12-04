#!/usr/bin/env bash
# Ejecuta todas las pruebas de tests/*.sh y falla si alguna falla.
set -uo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
estado=0
for t in "$DIR"/*.sh; do
  [ "$(basename "$t")" = "run.sh" ] && continue
  echo "== $(basename "$t")"
  bash "$t" || { echo "FALLO: $(basename "$t")"; estado=1; }
done
exit $estado
