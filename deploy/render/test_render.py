"""Regresiones aisladas: fallar sin PostgreSQL/secretos, nunca leer datos locales."""
import os
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[2]
FICTITIOUS = {
    "CLINITENS_RENDER_DEMO": "1",
    "SECRET_KEY": "valor-ficticio-render-035-exclusivo-pruebas-1234567890-abcdefghijklmn",
    "DATABASE_URL": "postgresql://demo:clave_ficticia@localhost:55432/demo_ficticia",
    "RENDER_EXTERNAL_HOSTNAME": "clinitens-qa-ficticio.onrender.com",
}


class RenderSettingsTests(unittest.TestCase):
    def child(self, script, changes=None):
        environment = dict(os.environ)
        for key in (*FICTITIOUS, "DJANGO_SETTINGS_MODULE", "CLINITENS_TEST_DATABASE", "CLINITENS_TALLER_INVITADOS",
                    "DJANGO_SUPERUSER_USERNAME", "DJANGO_SUPERUSER_EMAIL", "DJANGO_SUPERUSER_PASSWORD"):
            environment.pop(key, None)
        environment.update(FICTITIOUS)
        environment.update(changes or {})
        for key in tuple(environment):
            if environment[key] is None:
                environment.pop(key)
        result = subprocess.run(
            [sys.executable, "-c", script], cwd=ROOT, env=environment,
            text=True, capture_output=True, timeout=60,
        )
        return result

    def settings_child(self, changes=None, assertions=""):
        # Cualquier lectura de .env o apertura SQLite convierte la prueba en fallo.
        return self.child('''
import environ, sqlite3
def forbidden(*args, **kwargs):
    raise AssertionError("No se permite abrir .env ni SQLite al cargar Render")
environ.Env.read_env = forbidden
sqlite3.connect = forbidden
import core.render_demo_settings as s
''' + assertions, changes)

    def test_secure_configuration_ignores_local_overrides(self):
        result = self.settings_child({
            "CLINITENS_READ_ENV": "1", "DEBUG": "true",
            "SESSION_COOKIE_SECURE": "false", "CSRF_COOKIE_SECURE": "false",
            "SECURE_SSL_REDIRECT": "false", "ALLOWED_HOSTS": "*",
        }, '''
assert not s.DEBUG
assert s.SESSION_COOKIE_SECURE and s.CSRF_COOKIE_SECURE and s.SECURE_SSL_REDIRECT
assert s.ALLOWED_HOSTS == ["clinitens-qa-ficticio.onrender.com"]
assert s.DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql"
assert s.DATABASES["default"]["OPTIONS"]["sslmode"] == "require"
assert s.MEDIA_ROOT != s.BASE_DIR / "media"
assert s.EMAIL_BACKEND == "django.core.mail.backends.dummy.EmailBackend"
assert s.MIDDLEWARE[1] == "whitenoise.middleware.WhiteNoiseMiddleware"
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_demo_flag_fails(self):
        self.assertNotEqual(self.settings_child({"CLINITENS_RENDER_DEMO": None}).returncode, 0)

    def test_missing_or_weak_secret_fails(self):
        for secret in (None, "short", "x" * 60):
            with self.subTest(secret_type="missing" if secret is None else "weak"):
                self.assertNotEqual(self.settings_child({"SECRET_KEY": secret}).returncode, 0)

    def test_no_database_fallback_or_credential_leak(self):
        for database in (None, "sqlite:///db.sqlite3", "postgresql://localhost/demo",
                         "postgresql://qa:password-should-not-leak@[bad/db"):
            with self.subTest(database_type="missing" if database is None else "invalid"):
                result = self.settings_child({"DATABASE_URL": database})
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("password-should-not-leak", result.stderr)

    def test_host_must_be_render_hostname(self):
        for host in (None, "*", "https://demo.onrender.com", "demo.onrender.com.evil.test"):
            with self.subTest(host=host):
                self.assertNotEqual(self.settings_child({"RENDER_EXTERNAL_HOSTNAME": host}).returncode, 0)

    def test_taller_flag_controls_public_login_and_entry_without_database(self):
        for value, enabled in ((None, False), ("false", False), ("1", True)):
            with self.subTest(flag=value):
                result = self.child('''
import os
os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
import django
django.setup()
from django.conf import settings
from django.db.backends.base.base import BaseDatabaseWrapper
from django.test import Client
from django.urls import reverse
def forbidden(*args, **kwargs):
    raise AssertionError("No conectar PostgreSQL para comprobar la entrada pública")
BaseDatabaseWrapper.connect = forbidden
client = Client(HTTP_HOST="clinitens-qa-ficticio.onrender.com", HTTP_X_FORWARDED_PROTO="https")
response = client.get("/accounts/login/")
assert response.status_code == 200, response.status_code
enabled = settings.CLINITENS_TALLER_INVITADOS
assert enabled is EXPECTED
assert ("Ingresar con código de taller" in response.content.decode()) is enabled
response = client.get(reverse("clinitens_simulacion:taller_ingreso"))
assert response.status_code == (200 if enabled else 404), response.status_code
if enabled:
    assert "Entrar al taller" in response.content.decode()
'''.replace("EXPECTED", repr(enabled)), {"CLINITENS_TALLER_INVITADOS": value})
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_wsgi_loads_without_database_connection(self):
        result = self.child('''
import os
os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
from django.db.backends.base.base import BaseDatabaseWrapper
def forbidden(*args, **kwargs):
    raise AssertionError("No conectar base durante importación WSGI")
BaseDatabaseWrapper.connect = forbidden
from core.wsgi import application
assert callable(application)
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_admin_bootstrap_is_idempotent_and_never_resets_password(self):
        result = self.child('''
import os
os.environ["DJANGO_SETTINGS_MODULE"] = "core.test_settings"
import django
django.setup()
from django.conf import settings
from django.core.management import call_command
from django.contrib.auth import get_user_model
call_command("migrate", verbosity=0)
# Solo la fixture en memoria se presenta al helper, nunca a la config pública.
settings.SETTINGS_MODULE = "core.render_demo_settings"
os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
os.environ.update(DJANGO_SUPERUSER_USERNAME="admin_ficticio_035",
                  DJANGO_SUPERUSER_EMAIL="demo@example.test",
                  DJANGO_SUPERUSER_PASSWORD="Solo-Pruebas-035-8$K37ficticio")
from deploy.render.bootstrap_admin import main
main()
user = get_user_model().objects.get(username="admin_ficticio_035")
assert user.is_superuser and user.check_password(os.environ["DJANGO_SUPERUSER_PASSWORD"])
original = user.password
os.environ["DJANGO_SUPERUSER_PASSWORD"] = "Otro-valor-ficticio-035"
main()
user.refresh_from_db()
assert user.password == original
assert get_user_model().objects.count() == 1
''')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("Solo-Pruebas", result.stdout + result.stderr)

    def test_bootstrap_rejects_local_settings_before_reading_env(self):
        result = self.child('''
import os, environ
os.environ["DJANGO_SETTINGS_MODULE"] = "core.settings"
def forbidden(*args, **kwargs):
    raise AssertionError("Intentó cargar .env")
environ.Env.read_env = forbidden
from deploy.render.bootstrap_admin import main
try:
    main()
except RuntimeError as error:
    assert "solo se permite" in str(error)
else:
    raise AssertionError("Aceptó configuración local")
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_deploy_checks_only_report_deliberate_hsts_limits(self):
        result = self.child('''
import os
os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
import django
django.setup()
from django.core.checks import run_checks
messages = run_checks(include_deployment_checks=True)
unexpected = [message.id for message in messages if message.id not in {"security.W005", "security.W021"}]
assert not unexpected, unexpected
''')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_collectstatic_and_wsgi_serve_static_but_protect_media(self):
        result = self.child('''
import os
os.environ["DJANGO_SETTINGS_MODULE"] = "core.render_demo_settings"
import django
django.setup()
from tempfile import TemporaryDirectory
from pathlib import Path
from django.test import Client, override_settings
from django.core.management import call_command
from django.db.backends.base.base import BaseDatabaseWrapper
def forbidden(*args, **kwargs):
    raise AssertionError("El smoke de estáticos/medios no debe abrir una base")
BaseDatabaseWrapper.connect = forbidden
with TemporaryDirectory(prefix="clinitens-render035-") as temporary:
    with override_settings(STATIC_ROOT=Path(temporary) / "static", MEDIA_ROOT=Path(temporary) / "media"):
        call_command("collectstatic", interactive=False, verbosity=0)
        client = Client(HTTP_HOST="clinitens-qa-ficticio.onrender.com", HTTP_X_FORWARDED_PROTO="https")
        response = client.get("/static/css/tokens.css")
        assert response.status_code == 200, response.status_code
        assert "text/css" in response["Content-Type"]
        response.close()
        media = Path(temporary) / "media" / "no-publicar.pdf"
        media.parent.mkdir()
        media.write_bytes(b"%PDF-1.4 ficticio")
        response = client.get("/media/no-publicar.pdf")
        assert response.status_code == 302, response.status_code
        assert "/accounts/login/" in response["Location"]
''')
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
