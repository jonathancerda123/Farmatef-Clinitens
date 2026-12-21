"""Almacenamiento privado y acotado para los adjuntos de la demo temporal."""
import hashlib
from pathlib import PurePosixPath
from tempfile import SpooledTemporaryFile
from urllib.parse import urljoin

from django.apps import apps
from django.conf import settings
from django.core.exceptions import ValidationError, SuspiciousFileOperation
from django.core.files.base import ContentFile, File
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
    chunk_size = 512 * 1024

    @property
    def model(self):
        return apps.get_model("CliniTensDocenteApp", "ArchivoDemo")

    @property
    def chunk_model(self):
        return apps.get_model("CliniTensDocenteApp", "FragmentoArchivoDemo")

    def _open(self, name, mode="rb"):
        if mode not in {"r", "rb"}:
            raise ValueError("Solo lectura mediante open; usar save para cargar.")
        row = self.model.objects.defer("contenido").filter(ruta=name).first()
        if row is not None:
            if not row.fragmentado:
                return ContentFile(bytes(row.contenido), name=name)
            temporary = SpooledTemporaryFile(max_size=self.chunk_size)
            digest = hashlib.sha256()
            size = 0
            try:
                chunks = self.chunk_model.objects.filter(archivo_id=name).order_by("indice").values_list("contenido", flat=True)
                for chunk in chunks.iterator(chunk_size=1):
                    digest.update(chunk)
                    size += temporary.write(chunk)
                if size != row.tamano or digest.hexdigest() != row.sha256:
                    raise FileNotFoundError("Contenido incompleto; conservar el original para recuperar.")
                temporary.seek(0)
                return File(temporary, name=name)
            except Exception:
                temporary.close()
                raise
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
        declared_size = content.size
        if declared_size > self.file_limit:
            raise ValidationError("Cada archivo puede pesar como máximo 50 MB.")
        if declared_size <= 0:
            raise ValidationError("El archivo está vacío.")
        with transaction.atomic():
            if connection.vendor == "postgresql":
                # Serializa el presupuesto y la reserva de nombre entre procesos.
                with connection.cursor() as cursor:
                    cursor.execute("SELECT pg_advisory_xact_lock(610035)")
            if self.available(name):
                raise ValidationError("El archivo ya está disponible; no se sobrescribió.")
            used = self.model.objects.aggregate(total=Sum("tamano"))["total"] or 0
            if used + declared_size > self.total_limit:
                raise ValidationError("Se alcanzó el límite de adjuntos de esta demo.")
            row = self.model.objects.create(ruta=name, contenido=b"", tamano=declared_size,
                                            sha256="", fragmentado=True)
            digest = hashlib.sha256()
            size, index = 0, 0
            for block in content.chunks(chunk_size=self.chunk_size):
                # InMemoryUploadedFile puede devolver todo el archivo en un bloque.
                for offset in range(0, len(block), self.chunk_size):
                    chunk = block[offset:offset + self.chunk_size]
                    size += len(chunk)
                    if size > declared_size:
                        raise ValidationError("El tamaño recibido no coincide; no se guardó el archivo.")
                    digest.update(chunk)
                    self.chunk_model.objects.create(archivo=row, indice=index, contenido=chunk)
                    index += 1
            if size != declared_size:
                raise ValidationError("El tamaño recibido no coincide; no se guardó el archivo.")
            row.sha256 = digest.hexdigest()
            row.save(update_fields=["sha256"])
        return name
