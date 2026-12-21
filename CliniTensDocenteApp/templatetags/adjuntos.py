from django import template

register = template.Library()


@register.filter
def nombre_adjunto(nombre):
    """Etiqueta de presentación; el nombre guardado no se modifica."""
    if nombre.startswith("codex-clipboard-"):
        return "Fotografía adjunta"
    return nombre.rsplit(".", 1)[0].replace("_", " ").strip()
