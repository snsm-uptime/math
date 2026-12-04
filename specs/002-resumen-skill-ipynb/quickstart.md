# Quickstart: validar `resumen-ipynb`

Prerequisitos: repositorio en la rama `002-resumen-skill-ipynb`, `.venv` creado (`source .venv/bin/activate`), y las dependencias de `.venv` instaladas (pandas, numpy, scipy, nbformat, nbconvert, ipykernel).

## 1. Generar el resumen de un tema

```text
/resumen-ipynb 02-reglas-y-bayes
```

Esperado: se crea `3-probabilidad-estadistica/resumen/02-reglas-y-bayes/<slug>.ipynb` (o la skill pregunta antes de reemplazar `bayes.ipynb`).

## 2. Comprobar que ejecuta

```bash
source .venv/bin/activate
skills/resumen-ipynb/scripts/execute_check.sh 3-probabilidad-estadistica/resumen/02-reglas-y-bayes/<slug>.ipynb
```

Esperado: código de salida 0 y ninguna celda con error.

## 3. Comprobar la terminología

Buscar en el notebook los términos de `_Evitar_` de `GLOSSARY.md` (p. ej. "Accuracy", "p-value", "Gaussiana"). Esperado: ninguna aparición fuera de una nota que los nombre como alias.

## 4. Prueba de humo del repositorio

```bash
tests/run.sh
```

Esperado: la prueba `resumen-ipynb.sh` pasa.

## 5. Confirmar la protección de sobrescritura

Repetir el paso 1 para un tema con notebook existente. Esperado: la skill pregunta y no reemplaza el archivo sin confirmación.
