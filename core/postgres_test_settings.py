"""Pruebas contra el PostgreSQL aislado del laboratorio local."""
from os import environ
from pathlib import Path

from .test_settings import *  # noqa: F403


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "HOST": "127.0.0.1",
        "PORT": "55432",
        "NAME": "clinitens_qa",
        "USER": "clinitens_qa",
        "PASSWORD": "clinitens_qa_ficticia",
        "CONN_MAX_AGE": 0,
        "OPTIONS": {"options": "-c statement_timeout=15000"},
        "TEST": {"NAME": "test_clinitens_qa"},
    },
}

if environ.get("CLINITENS_QA_CONTAINER") == "1":
    DATABASES["default"]["HOST"] = "postgres"
    DATABASES["default"]["PORT"] = "5432"
    DATABASES["default"]["OPTIONS"]["connect_timeout"] = 3
    ALLOWED_HOSTS = [*ALLOWED_HOSTS, "web"]
    MEDIA_ROOT = Path("/qa/media")

    # El perfil HTTP incluye el costo del hash normal de contraseñas.
    PASSWORD_HASHERS = ["django.contrib.auth.hashers.PBKDF2PasswordHasher"]
    STATIC_ROOT = Path("/srv/static")
    MIDDLEWARE = [MIDDLEWARE[0], "whitenoise.middleware.WhiteNoiseMiddleware", *MIDDLEWARE[1:]]
