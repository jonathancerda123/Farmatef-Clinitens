"""Tráfico HTTP de estudiantes ficticios, limitado al Compose de QA."""
import json
from collections import deque
from pathlib import Path

from locust import HttpUser, between, events, task
from locust.exception import StopUser


QA_HOST = "http://web:8000"
LOGIN = "/accounts/login/"
CSRF_COOKIE = "clinitens_postgresqa_csrf"


@events.test_start.add_listener
def load_course(environment, **kwargs):
    if environment.host != QA_HOST:
        raise SystemExit("La carga HTTP solo apunta al servicio web ficticio de Compose.")
    if environment.parsed_options.num_users not in range(1, 46):
        raise SystemExit("Para este curso usa entre 1 y 45 sesiones.")
    data = json.loads(Path("/evidence/curso.json").read_text(encoding="utf-8"))
    environment.qa_students = deque(data["students"])
    environment.qa_lot = data["lot"]
    environment.qa_list = data["list"]


def expect(response, status, content=None):
    if response.status_code == 0:
        # Locust conserva la excepción de transporte al cerrar el contexto.
        return False
    if response.status_code != status:
        response.failure(f"HTTP {response.status_code}, se esperaba {status}")
        return False
    if content and content not in response.text:
        response.failure(f"Marcador de flujo ausente: {content}")
        return False
    response.success()
    return True


class Estudiante(HttpUser):
    wait_time = between(2, 5)

    def on_start(self):
        if not self.environment.qa_students:
            raise StopUser()
        self.record = self.environment.qa_students.popleft()
        self.has_submitted = False
        with self.client.get(LOGIN, name="01 Formulario de acceso", catch_response=True,
                             allow_redirects=False, timeout=30) as response:
            login_form_seen = expect(response, 200, "csrfmiddlewaretoken")
        if not login_form_seen:
            raise StopUser()
        token = self.client.cookies.get(CSRF_COOKIE)
        with self.client.post(
            LOGIN,
            data={"login": self.record["login"], "password": "Clave-ficticia-789",
                  "next": self.environment.qa_list, "csrfmiddlewaretoken": token},
            name="02 Iniciar sesión", catch_response=True, allow_redirects=False, timeout=30,
        ) as response:
            login_confirmed = expect(response, 302)
            if login_confirmed and response.headers.get("Location") != self.environment.qa_list:
                response.failure("El acceso no redirigió a la práctica interna")
                login_confirmed = False
        if not login_confirmed:
            raise StopUser()

    @task
    def practica(self):
        with self.client.get(self.environment.qa_list, name="03 Listar recetas",
                             catch_response=True, allow_redirects=False, timeout=30) as response:
            if not expect(response, 200, self.record["number"]):
                return
        if not self.has_submitted:
            with self.client.get(self.record["detail"], name="04 Abrir receta",
                                 catch_response=True, allow_redirects=False, timeout=30) as response:
                if not expect(response, 200, 'id="decision-practica"'):
                    return
            self.has_submitted = True
            with self.client.post(
                self.record["submit"],
                data={"decision": "DISPENSAR", "intento": 1,
                      f"lote_{self.record['line']}": self.environment.qa_lot,
                      "csrfmiddlewaretoken": self.client.cookies.get(CSRF_COOKIE)},
                name="05 Registrar decisión y dispensar", catch_response=True,
                allow_redirects=False, timeout=30,
            ) as response:
                if expect(response, 302):
                    location = response.headers.get("Location", "")
                    if not location.startswith("/farmatef/practica/dispensaciones/"):
                        response.failure("La decisión no redirigió a una dispensación registrada")
        with self.client.get(self.record["detail"], name="06 Consultar evaluación",
                             catch_response=True, allow_redirects=False, timeout=30) as response:
            expect(response, 200, "Dispensación registrada")
