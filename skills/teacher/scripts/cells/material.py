"""Celda de material de apoyo: imágenes con su texto reconocido y archivos que no se pudieron leer."""
from pathlib import Path


def construir(ctx):
    imagenes, omitidos = ctx["imagenes"], ctx["omitidos"]
    if not imagenes and not omitidos:
        return []
    partes = ["## Material de apoyo\n\nArchivos de la carpeta de origen que no son notas de texto."]
    for img in imagenes:
        texto = ctx["leer"](img) if img in ctx["textos"] else "(no se pudo leer el texto de la imagen)"
        partes.append(f"**Imagen:** [[{Path(img).name}|{Path(img).stem}]]\n\n> " + texto.replace("\n", "\n> "))
    if omitidos:
        lista = "\n".join(f"- [[{nombre}|{nombre}]]: {motivo}" for nombre, motivo in omitidos)
        partes.append("**Archivos no incluidos:**\n\n" + lista)
    return [("markdown", "\n\n".join(partes))]
