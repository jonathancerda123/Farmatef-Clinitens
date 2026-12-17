"""Alta explícita e idempotente del catálogo de cargos; nunca reasigna perfiles."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
CARGOS = (("Alumno", "RESTRICTED"), ("Docente", "MANAGER"), ("Administrador", "ADMIN"))


def cargar():
    from django.db import transaction
    from UsuarioApp.models import Position
    with transaction.atomic():
        existentes = list(Position.objects.select_for_update().all())
        for nombre, codigo in CARGOS:
            if any(p.user_position.casefold() == nombre.casefold() and
                   (p.user_position != nombre or p.permission_code != codigo) for p in existentes):
                raise ValueError("Cargo existente incompatible; revisar sin modificar datos.")
            if any(p.permission_code == codigo and p.user_position != nombre for p in existentes):
                raise ValueError("Código ya utilizado por otro cargo; revisar sin modificar datos.")
        creados = 0
        for nombre, codigo in CARGOS:
            _, nuevo = Position.objects.get_or_create(user_position=nombre, defaults={"permission_code": codigo})
            creados += nuevo
        return creados


if __name__ == "__main__":
    if os.environ.get("DJANGO_SETTINGS_MODULE", "core.render_demo_settings") != "core.render_demo_settings":
        raise RuntimeError("Solo demo Render.")
    os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
    import django
    django.setup()
    print(f"CARGOS_DEMO creados={cargar()}; Alumno=RESTRICTED, Docente=MANAGER, Administrador=ADMIN; sin reasignar perfiles", flush=True)
