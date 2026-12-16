"""Alta inicial opcional: no imprime ni restablece credenciales existentes."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.render_demo_settings")


def main():
    if os.environ.get("DJANGO_SETTINGS_MODULE") != "core.render_demo_settings":
        raise RuntimeError("El alta inicial solo se permite en la demo Render.")
    import django
    django.setup()
    from django.conf import settings
    from django.contrib.auth import get_user_model
    from django.contrib.auth.password_validation import validate_password
    from django.core.exceptions import ImproperlyConfigured

    if settings.SETTINGS_MODULE != "core.render_demo_settings":
        raise ImproperlyConfigured("El alta inicial solo se permite en la demo Render.")
    names = ("DJANGO_SUPERUSER_USERNAME", "DJANGO_SUPERUSER_EMAIL", "DJANGO_SUPERUSER_PASSWORD")
    username, email, password = (os.environ.get(name, "") for name in names)
    if not any((username, email, password)):
        return
    if not all((username, email, password)):
        raise ImproperlyConfigured("Completa las tres variables del administrador inicial.")
    user_model = get_user_model()
    # Nunca cambiar la contraseña, cargo ni estado de una cuenta que ya existe.
    if user_model.objects.filter(username=username).exists():
        return
    candidate = user_model(username=username, email=email)
    validate_password(password, candidate)
    user_model.objects.create_superuser(username=username, email=email, password=password)
    print("Administrador inicial de la demo creado; retirar sus variables del servicio.")


if __name__ == "__main__":
    main()
