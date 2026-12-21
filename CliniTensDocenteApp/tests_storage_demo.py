from contextlib import ExitStack
import hashlib
from datetime import date, time
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import OperationalError
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from core.clinical_storage import DemoClinicalStorage, clinical_storage
from core.test_helpers import usuario
from .models import ArchivoDemo, FragmentoArchivoDemo, CasoClinico, CasoMultimedia, Paciente, PacienteMultimedia, ResultadoDiagnostico


@override_settings(CLINITENS_DEMO_DB_MEDIA=True)
class StorageDemoTests(TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        root = self.stack.enter_context(TemporaryDirectory())
        self.stack.enter_context(override_settings(MEDIA_ROOT=root))
        self.storage = DemoClinicalStorage()
        for model in (CasoMultimedia, PacienteMultimedia, ResultadoDiagnostico):
            self.stack.enter_context(patch.object(model._meta.get_field("archivo"), "storage", self.storage))
        self.teacher = usuario("propietario", "MANAGER")
        self.other = usuario("otro", "MANAGER")
        self.student = usuario("alumno")
        self.admin = usuario("admin", "ADMIN")
        self.case = CasoClinico.objects.create(titulo="Fixture", contenido="Texto", creado_por=self.teacher)
        self.name = "clinitens/casos/2026/12/original.pdf"
        self.attachment = CasoMultimedia.objects.create(caso=self.case, archivo=self.name)
        self.url = reverse("clinitensdocente:caso_adjunto_recuperar", args=[self.attachment.pk])
        self.data = b"%PDF-1.4\ncontenido ficticio"

    def upload(self, name="original.pdf", data=None):
        return {"archivo": SimpleUploadedFile(name, data or self.data)}

    def test_recuperacion_no_modifica_relaciones_ni_padre_y_persiste_sin_disco(self):
        duplicate = CasoMultimedia.objects.create(caso=self.case, archivo=self.name)
        before = CasoClinico.objects.values().get(pk=self.case.pk)
        self.client.force_login(self.teacher)
        self.assertContains(self.client.get(self.url), "Recuperar archivo")
        self.assertFalse(ArchivoDemo.objects.exists())
        self.assertEqual(self.client.post(self.url, self.upload()).status_code, 302)
        self.attachment.refresh_from_db()
        self.assertEqual(self.attachment.archivo.name, self.name)
        self.assertEqual(CasoClinico.objects.values().get(pk=self.case.pk), before)
        self.assertEqual(list(self.case.archivos.values_list("pk", flat=True)), [self.attachment.pk, duplicate.pk])
        with TemporaryDirectory() as empty, override_settings(MEDIA_ROOT=empty):
            self.assertEqual(DemoClinicalStorage().open(self.name).read(), self.data)
            response = self.client.get("/media/" + self.name)
            self.assertEqual(b"".join(response.streaming_content), self.data)
        self.assertEqual(ArchivoDemo.objects.get().tamano, len(self.data))
        self.assertContains(self.client.post(self.url, self.upload()), "no se sobrescribió")
        self.assertEqual(ArchivoDemo.objects.count(), 1)

    def test_nombre_y_contenido_incorrectos_no_escriben(self):
        self.client.force_login(self.teacher)
        for upload in (self.upload("otro.pdf"), self.upload(data=b"esto no es PDF")):
            self.assertEqual(self.client.post(self.url, upload).status_code, 200)
            self.assertFalse(ArchivoDemo.objects.exists())

    def test_permisos_directos_csrf_y_descarga_privada(self):
        self.assertEqual(self.client.post(self.url, self.upload()).status_code, 302)
        for actor in (self.other, self.student):
            self.client.force_login(actor)
            self.assertIn(self.client.get(self.url).status_code, (403, 404))
            self.assertIn(self.client.post(self.url, self.upload()).status_code, (403, 404))
        csrf = Client(enforce_csrf_checks=True)
        csrf.force_login(self.teacher)
        self.assertEqual(csrf.post(self.url, self.upload()).status_code, 403)
        self.storage.restore(self.name, ContentFile(self.data))
        self.client.force_login(self.other)
        self.assertEqual(self.client.get("/media/" + self.name).status_code, 404)
        self.assertEqual(ArchivoDemo.objects.count(), 1)

    def test_admin_recupera_paciente_y_retiro_no_purga_bytes(self):
        patient = Paciente.objects.create(rut="6.789.124-4", nombre_completo="Fixture", edad=82,
                                         fecha_nacimiento=date(1944, 1, 1), sexo="M", creado_por=self.teacher)
        attachment = PacienteMultimedia.objects.create(paciente=patient, archivo="clinitens/pacientes/original.pdf")
        self.client.force_login(self.admin)
        url = reverse("clinitensdocente:paciente_adjunto_recuperar", args=[attachment.pk])
        self.assertEqual(self.client.post(url, self.upload()).status_code, 302)
        remove = reverse("clinitensdocente:paciente_adjunto_retirar", args=[attachment.pk])
        self.assertContains(self.client.get(remove), "Confirmar retiro")
        self.assertTrue(PacienteMultimedia.objects.filter(pk=attachment.pk).exists())
        self.assertEqual(self.client.post(remove).status_code, 302)
        self.assertTrue(ArchivoDemo.objects.exists())
        self.assertEqual(self.client.get("/media/clinitens/pacientes/original.pdf").status_code, 404)

    def test_limites_no_guardan_parcial_y_no_colisionan_con_rutas_perdidas(self):
        with patch.object(self.storage, "total_limit", 3):
            self.client.force_login(self.teacher)
            self.assertContains(self.client.post(self.url, self.upload()), "límite")
            self.assertFalse(ArchivoDemo.objects.exists())
            result = self.client.post(reverse("clinitensdocente:casos"), {
                "titulo": "No crear parcial", "contenido": "Texto", "archivos": self.upload()["archivo"]})
            self.assertEqual(result.status_code, 200, result.content.decode())
            self.assertFalse(CasoClinico.objects.filter(titulo="No crear parcial").exists())
        saved = self.storage.save(self.name, ContentFile(self.data))
        self.assertNotEqual(saved, self.name)
        with patch.object(self.storage, "file_limit", 2), self.assertRaises(ValidationError):
            self.storage.restore(self.name, ContentFile(self.data))

    def test_demo_exclusiva_y_health_no_expone_datos(self):
        self.assertIsInstance(clinical_storage(), DemoClinicalStorage)
        self.assertEqual(self.client.get(reverse("render_health")).json(),
                         {"status": "ok", "release": "adjuntos061-fragmentos"})
        with patch("core.render_health.connection.cursor", side_effect=OperationalError("Fallo ficticio")):
            unavailable = self.client.get(reverse("render_health"))
            self.assertEqual(unavailable.status_code, 503)
            self.assertNotContains(unavailable, "Fallo ficticio", status_code=503)
        with override_settings(CLINITENS_DEMO_DB_MEDIA=False):
            self.client.force_login(self.teacher)
            self.assertEqual(self.client.get(self.url).status_code, 403)
            self.assertEqual(self.client.get(reverse("render_health")).status_code, 404)

    def test_resultado_recupera_pdf_sin_alterar_publicacion_ni_vinculos(self):
        patient = Paciente.objects.create(rut="6.789.124-4", nombre_completo="Fixture", edad=82,
                                         fecha_nacimiento=date(1944, 1, 1), sexo="M", creado_por=self.teacher)
        result = ResultadoDiagnostico.objects.create(paciente=patient, caso_clinico=self.case,
            nombre_examen="Fixture", fecha=date(2026, 12, 21), hora=time(8), categoria="LAB",
            publicacion="OCULTO", creado_por=self.teacher, archivo="clinitens/resultados/original.pdf")
        before = ResultadoDiagnostico.objects.values().get(pk=result.pk)
        url = reverse("clinitensdocente:resultado_adjunto_recuperar", args=[result.pk])
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url, self.upload()).status_code, 404)
        self.client.force_login(self.admin)
        self.assertEqual(self.client.post(url, self.upload()).status_code, 302)
        self.assertEqual(ResultadoDiagnostico.objects.values().get(pk=result.pk), before)

    def test_fragmentos_acotados_integridad_y_lectura_con_seek(self):
        data = b"%PDF-1.4\n" + b"simulado\n" * 300000
        self.storage.restore(self.name, SimpleUploadedFile("original.pdf", data))
        row = ArchivoDemo.objects.get(ruta=self.name)
        self.assertTrue(row.fragmentado)
        self.assertEqual(bytes(row.contenido), b"")
        fragments = list(row.fragmentos.order_by("indice").values_list("contenido", flat=True))
        self.assertGreater(len(fragments), 1)
        self.assertTrue(all(len(chunk) <= self.storage.chunk_size for chunk in fragments))
        with self.storage.open(self.name) as recovered:
            self.assertEqual(recovered.read(), data)
            recovered.seek(self.storage.chunk_size - 7)
            self.assertEqual(recovered.read(30), data[self.storage.chunk_size - 7:self.storage.chunk_size + 23])
        first = row.fragmentos.first()
        first.contenido = b"alterado"
        first.save(update_fields=["contenido"])
        with self.assertRaises(FileNotFoundError):
            self.storage.open(self.name)

    def test_fallo_a_mitad_revierte_bytes_y_metadata_pero_no_relacion(self):
        content = ContentFile(self.data)
        def interrupted(**kwargs):
            yield self.data[:5]
            raise OSError("Fallo ficticio")
        with patch.object(content, "chunks", interrupted), self.assertRaises(OSError):
            self.storage.restore(self.name, content)
        self.assertFalse(ArchivoDemo.objects.exists())
        self.assertFalse(FragmentoArchivoDemo.objects.exists())
        self.assertTrue(CasoMultimedia.objects.filter(pk=self.attachment.pk).exists())

    def test_formato_previo_permanece_legible_sin_reescribir(self):
        ArchivoDemo.objects.create(ruta=self.name, contenido=self.data, tamano=len(self.data),
                                   sha256=hashlib.sha256(self.data).hexdigest())
        with self.storage.open(self.name) as recovered:
            self.assertEqual(recovered.read(), self.data)
        self.assertFalse(FragmentoArchivoDemo.objects.exists())

    def test_descarga_explicita_de_video_conserva_bytes_y_permisos(self):
        name = "clinitens/casos/fixture.mp4"
        data = b"\x00\x00\x00\x18ftypmp42" + b"video ficticio"
        CasoMultimedia.objects.create(caso=self.case, archivo=name)
        self.storage.restore(name, ContentFile(data))
        self.client.force_login(self.teacher)
        response = self.client.get("/media/" + name + "?descargar=1")
        self.assertTrue(response["Content-Disposition"].startswith("attachment;"))
        self.assertEqual(b"".join(response.streaming_content), data)
        self.client.force_login(self.other)
        self.assertEqual(self.client.get("/media/" + name + "?descargar=1").status_code, 404)
