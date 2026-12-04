"""Preguntas de validación (8). Su resolución completa se delega a /qna-ipynb (FR-010)."""
import re


def construir(ctx):
    preguntas = [f for f in ctx["archivos"] if "preguntas" in f.stem.lower()]
    if not preguntas:
        return [("markdown", "## Preguntas de validación\n\nPendiente: el tema no tiene archivo de preguntas.")]
    cuerpo = preguntas[0].read_text(encoding="utf-8")
    cuerpo = re.sub(r"^#+ .*\n", "", cuerpo, count=1).replace("<details>", "").replace("</details>", "")
    cuerpo = cuerpo.replace("<summary>Respuesta</summary>", "**Respuesta:**")
    return [
        ("markdown", "## Preguntas de validación\n\n" + cuerpo.strip()),
        ("markdown", "Para resolver estas preguntas paso a paso con notebook, usa `/qna-ipynb`."),
    ]
