"""Demo temporal Render: variables del servicio, PostgreSQL y medios efímeros.

No usar para producción ni para abrir la base local. El proceso de arranque
mantiene un único worker síncrono para la caché de credenciales de un solo uso.
"""
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

from django.core.exceptions import ImproperlyConfigured


if os.environ.get("CLINITENS_RENDER_DEMO") != "1":
    raise ImproperlyConfigured("Esta configuración requiere CLINITENS_RENDER_DEMO=1.")

_secret = os.environ.get("SECRET_KEY", "")
if len(_secret) < 50 or len(set(_secret)) < 5:
    raise ImproperlyConfigured("Configura un SECRET_KEY aleatorio de al menos 50 caracteres.")

_database_url = os.environ.get("DATABASE_URL", "")
try:
    _url = urlsplit(_database_url)
    _valid_db = (
        _url.scheme in {"postgres", "postgresql"}
        and _url.hostname and _url.username and _url.password
        and _url.path not in {"", "/"}
    )
except ValueError:
    _valid_db = False
if not _valid_db:
    raise ImproperlyConfigured("DATABASE_URL debe indicar la base PostgreSQL de la demo.")

_host = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "")
if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.onrender\.com", _host):
    raise ImproperlyConfigured("Falta RENDER_EXTERNAL_HOSTNAME válido para la demo.")

# Se establece antes de importar la configuración común: nunca cargar .env.
os.environ["CLINITENS_READ_ENV"] = "0"
from .settings import *  # noqa: E402,F403

DEBUG = False
SECRET_KEY = _secret
ALLOWED_HOSTS = [_host]
CSRF_TRUSTED_ORIGINS = [f"https://{_host}"]
DATABASES = {"default": env.db_url_config(_database_url)}  # noqa: F405
DATABASES["default"].update(CONN_MAX_AGE=0, CONN_HEALTH_CHECKS=True)
DATABASES["default"].setdefault("OPTIONS", {})["sslmode"] = "require"

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 3600
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
X_FRAME_OPTIONS = "DENY"

MIDDLEWARE = list(MIDDLEWARE)  # noqa: F405
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}
# Fuera de static/ y de la base local; NO persistente en el plan Free.
MEDIA_ROOT = Path(tempfile.gettempdir()) / "clinitens-render-demo-media"
CLINITENS_DEMO_DB_MEDIA = True
WHITENOISE_USE_FINDERS = False
WHITENOISE_AUTOREFRESH = False

# No enviar recuperación ni credenciales a logs; SMTP Free no está disponible.
EMAIL_BACKEND = "django.core.mail.backends.dummy.EmailBackend"
ACCOUNT_EMAIL_VERIFICATION = "none"
CLINITENS_TALLER_INVITADOS = env.bool("CLINITENS_TALLER_INVITADOS", default=False)
NPM_BIN_PATH = "npm"
CACHES = {"default": {
    "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    "LOCATION": "clinitens-render-demo",
    "TIMEOUT": 600,
}}
