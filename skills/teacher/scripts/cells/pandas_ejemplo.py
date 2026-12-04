"""Ejemplo con pandas y comparación con referencia (6). Datos en ejemplos/<tema>.json."""
import json
import math


def construir(ctx):
    ruta = ctx["ejemplos_dir"] / f"{ctx['tema']}.json"
    if not ruta.exists():
        return [("markdown", "## Ejemplo en Python\n\nPendiente: este tema aún no tiene un ejemplo "
                 f"en `skills/teacher/ejemplos/{ctx['tema']}.json`.")]
    ej = json.loads(ruta.read_text(encoding="utf-8"))
    datos = json.dumps(ej["datos"], ensure_ascii=False, indent=4)
    calculos = json.dumps(ej["calculos"], ensure_ascii=False, indent=4)
    return [
        ("markdown", f"## Ejemplo en Python\n\n{ej['titulo']}"),
        ("code", "import math\nimport numpy as np\nimport pandas as pd\n\n"
                 f"datos = {datos}\n"
                 "df = pd.DataFrame([datos])\n"
                 "print(df.T)"),
        ("code", f"calculos = {calculos}\n"
                 "for c in calculos:\n"
                 "    valor = eval(c['expr'], {}, {**datos, 'np': np, 'math': math})\n"
                 "    ref = c['referencia']\n"
                 "    assert np.isclose(valor, ref, rtol=0.01), f\"{c['nombre']}: {valor} != {ref}\"\n"
                 "    print(f\"{c['nombre']} ({c['canonico']}): {valor:.4f} (referencia {ref})\")"),
    ]
