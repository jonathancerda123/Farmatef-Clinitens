"""Preparar y cotejar exclusivamente la fixture del curso de QA."""
import argparse
import io
import json
import os
from datetime import timedelta
from hashlib import sha256
from pathlib import Path

import django


COURSE = "QA 052 - Farmacia"
STUDENTS = 45
UNITS = 2
INITIAL_STOCK = 2 * STUDENTS
MANIFEST = Path("/evidence/curso.json")


def setup():
    if os.environ.get("DJANGO_SETTINGS_MODULE") != "core.postgres_test_settings":
        raise SystemExit("Ejecuta este comando en el contenedor web del laboratorio.")
    if os.environ.get("CLINITENS_QA_CONTAINER") != "1":
        raise SystemExit("El comando requiere el perfil web de Compose.")
    django.setup()


def seed():
    from django.contrib.auth.models import User
    from django.core.files.base import ContentFile
    from django.db import transaction
    from django.urls import reverse
    from django.utils import timezone
    from PIL import Image

    from CliniTensDocenteApp.models import CasoClinico, CasoMultimedia, Curso
    from core.test_helpers import usuario
    from FarmaTEFApp.models import LoteInventario, Medicamento, Receta, RecetaLinea

    with transaction.atomic():
        if User.objects.filter(username__startswith="qa052-").exists():
            raise SystemExit("Ya existe la fixture. Usa otro proyecto Compose o reinicia el laboratorio.")
        docente = usuario("qa052-docente", "MANAGER")
        curso = Curso.objects.create(nombre=COURSE, creado_por=docente)
        caso = CasoClinico.objects.create(titulo="Caso sintético QA 052", contenido="Continuidad QA", creado_por=docente)
        vencimiento = timezone.localdate() + timedelta(days=365)
        medicamento = Medicamento.objects.create(nombre="Producto ficticio QA 052", creado_por=docente)
        lote = LoteInventario.objects.create(
            medicamento=medicamento, registrado_por=docente, numero_lote="QA052",
            vence_el=vencimiento, unidades=INITIAL_STOCK,
        )
        records = []
        for number in range(1, STUDENTS + 1):
            alumno = usuario(f"qa052-alumno-{number:02}")
            curso.estudiantes.add(alumno)
            receta = Receta.objects.create(
                numero=f"QA052-{number:02}", persona_ficticia=f"Persona ficticia {number:02}",
                vence_el=vencimiento, creado_por=docente, curso=curso,
            )
            linea = RecetaLinea.objects.create(receta=receta, medicamento=medicamento, unidades=UNITS)
            records.append({
                "login": alumno.username, "number": receta.numero, "line": linea.pk,
                "detail": reverse("farmatef:practica_receta", args=[receta.pk]),
                "submit": reverse("farmatef:responder_receta", args=[receta.pk]),
            })
        image = io.BytesIO()
        Image.new("RGB", (16, 16), "#417674").save(image, format="PNG")
        adjunto = CasoMultimedia(caso=caso)
        adjunto.archivo.save("qa052.png", ContentFile(image.getvalue()))

    manifest = {
        "students": records, "lot": lote.pk, "media_url": adjunto.archivo.url,
        "media_sha256": sha256(image.getvalue()).hexdigest(),
        "list": reverse("farmatef:practica_recetas"),
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Curso con {len(records)} alumnos y recetas, lote de {INITIAL_STOCK} unidades, adjunto {adjunto.archivo.url}")


def verify(expected):
    from CliniTensDocenteApp.models import CasoMultimedia, Curso
    from FarmaTEFApp.models import Dispensacion, DispensacionLote, LoteInventario, RespuestaReceta

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    curso = Curso.objects.get(nombre=COURSE, creado_por__username="qa052-docente")
    adjunto = CasoMultimedia.objects.get(caso__titulo="Caso sintético QA 052", caso__creado_por=curso.creado_por)
    with adjunto.archivo.open("rb") as archivo:
        media_hash = sha256(archivo.read()).hexdigest()
    expected_pairs = {(row["login"], row["number"]) for row in manifest["students"][:expected]}
    respuestas = RespuestaReceta.objects.filter(receta__curso=curso)
    pairs = list(respuestas.filter(correcta=True, intento=1, decision="DISPENSAR")
                 .values_list("estudiante__username", "receta__numero"))
    dispensaciones = Dispensacion.objects.filter(receta__curso=curso)
    usos = DispensacionLote.objects.filter(dispensacion__receta__curso=curso)
    lote = LoteInventario.objects.get(pk=manifest["lot"], registrado_por=curso.creado_por, numero_lote="QA052")
    evidence = {
        "matriculas": curso.estudiantes.count(),
        "respuestas_totales": respuestas.count(),
        "respuestas_validas": len(pairs),
        "pares_esperados": set(pairs) == expected_pairs and len(pairs) == expected,
        "dispensaciones": dispensaciones.count(),
        "movimientos_validos": usos.filter(lote=lote, unidades=UNITS, dispensacion__es_simulada=True).count(),
        "movimientos_totales": usos.count(),
        "saldo": lote.unidades,
        "saldo_esperado": INITIAL_STOCK - (expected * UNITS),
        "adjunto_sha256": media_hash,
        "adjunto_integro": media_hash == manifest["media_sha256"],
    }
    print(json.dumps(evidence, indent=2))
    if not (
        evidence["matriculas"] == STUDENTS and evidence["pares_esperados"]
        and evidence["respuestas_totales"] == evidence["dispensaciones"]
        == evidence["movimientos_validos"] == evidence["movimientos_totales"] == expected
        and evidence["saldo"] == evidence["saldo_esperado"] and evidence["adjunto_integro"]
    ):
        raise SystemExit("La evidencia difiere del resultado esperado.")


def smoke(expected):
    import requests

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    base = "http://127.0.0.1:8000"
    login = "/accounts/login/"
    detail = manifest["students"][0]["detail"]
    media = manifest["media_url"]

    def check(response, status):
        if response.status_code != status:
            raise SystemExit(f"HTTP {response.status_code}, se esperaba {status}: {response.request.path_url}")

    with requests.Session() as client:
        client.trust_env = False
        check(client.get(base + detail, allow_redirects=False, timeout=10), 302)
        for username, path in (("qa052-alumno-01", detail), ("qa052-docente", media)):
            client.cookies.clear()
            check(client.get(base + login, timeout=10), 200)
            response = client.post(
                base + login,
                data={"login": username, "password": "Clave-ficticia-789", "next": path,
                      "csrfmiddlewaretoken": client.cookies["clinitens_postgresqa_csrf"]},
                allow_redirects=False, timeout=10,
            )
            check(response, 302)
            if response.headers.get("Location") != path:
                raise SystemExit(f"El acceso de {username} no redirigió al recurso esperado.")
            response = client.get(base + path, allow_redirects=False, timeout=10)
            check(response, 200)
            if username == "qa052-docente":
                if sha256(response.content).hexdigest() != manifest["media_sha256"]:
                    raise SystemExit("El adjunto descargado cambió.")
            else:
                marker = "Dispensación registrada" if expected else 'id="decision-practica"'
                if marker not in response.text:
                    raise SystemExit("El resultado estudiantil no coincide con el respaldo.")
                check(client.get(base + media, allow_redirects=False, timeout=10), 404)
    print("HTTP: redirección anónima, estudiante autorizado, adjunto privado y descarga íntegra.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("seed", "verify", "smoke"))
    parser.add_argument("--expected", type=int, choices=range(STUDENTS + 1), default=STUDENTS, metavar="0-45")
    args = parser.parse_args()
    setup()
    if args.action == "seed":
        seed()
    elif args.action == "verify":
        verify(args.expected)
    else:
        smoke(args.expected)
