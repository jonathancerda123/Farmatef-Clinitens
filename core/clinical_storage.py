"""Almacenamiento privado y acotado para los adjuntos de la demo temporal."""
import hashlib
from pathlib import PurePosixPath
from urllib.parse import urljoin

from django.apps import apps
from django.conf import settings
from django.core.exceptions import ValidationError, SuspiciousFileOperation
from django.core.files.base import ContentFile
from django.core.files.storage import Storage, default_storage
from django.db import connection, transaction
from django.db.models import Sum
from django.utils.encoding import filepath_to_uri


def clinical_storage():
    if getattr(settings, "CLINITENS_DEMO_DB_MEDIA", False):
        return DemoClinicalStorage()
    return default_storage


class DemoClinicalStorage(Storage):
    file_limit = 50 * 1024 * 1024
    total_limit = 256 * 1024 * 1024

    @property
    def model(self):
        return apps.get_model("CliniTensDocenteApp", "ArchivoDemo")

    def _open(self, name, mode="rb"):
        if mode not in {"r", "rb"}:
            raise ValueError("Solo lectura mediante open; usar save para cargar.")
        row = self.model.objects.filter(ruta=name).first()
        if row is not None:
            return ContentFile(bytes(row.contenido), name=name)
        return default_storage.open(name, mode)

    def available(self, name):
        return self.model.objects.filter(ruta=name).exists() or default_storage.exists(name)

    def exists(self, name):
        # También reservar las rutas de relaciones cuyos bytes se hayan perdido.
        if self.available(name):
            return True
        return any(apps.get_model("CliniTensDocenteApp", model).objects.filter(archivo=name).exists()
                   for model in ("CasoMultimedia", "PacienteMultimedia", "ResultadoDiagnostico"))

    def size(self, name):
        size = self.model.objects.filter(ruta=name).values_list("tamano", flat=True).first()
        return size if size is not None else default_storage.size(name)

    def url(self, name):
        return urljoin(settings.MEDIA_URL, filepath_to_uri(name))

    def _save(self, name, content):
        return self.restore(name.replace("\\", "/"), content)

    def restore(self, name, content):
        path = PurePosixPath(name)
        if path.is_absolute() or ".." in path.parts or "\\" in name or not name.startswith("clinitens/"):
            raise SuspiciousFileOperation("Ruta clínica no válida.")
        payload = bytearray()
        for chunk in content.chunks():
            payload.extend(chunk)
            if len(payload) > self.file_limit:
                raise ValidationError("Cada archivo puede pesar como máximo 50 MB.")
        if not payload:
            raise ValidationError("El archivo está vacío.")
        with transaction.atomic():
            if connection.vendor == "postgresql":
                # Serializa el presupuesto y la reserva de nombre entre procesos.
                with connection.cursor() as cursor:
                    cursor.execute("SELECT pg_advisory_xact_lock(610035)")
            if self.available(name):
                raise ValidationError("El archivo ya está disponible; no se sobrescribió.")
            used = self.model.objects.aggregate(total=Sum("tamano"))["total"] or 0
            if used + len(payload) > self.total_limit:
                raise ValidationError("Se alcanzó el límite de adjuntos de esta demo.")
            self.model.objects.create(ruta=name, contenido=bytes(payload), tamano=len(payload),
                                      sha256=hashlib.sha256(payload).hexdigest())
        return name
