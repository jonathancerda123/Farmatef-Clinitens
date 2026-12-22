"""Reglas académicas; no deduce carreras ni altera autoría o evaluaciones."""
from django.core.exceptions import ValidationError
from django.db import transaction
from UsuarioApp.models import Profile, Carrera
from core.permissions import es_administrador, es_docente_de_area


def responsable_id(objeto):
    return getattr(objeto, "responsable_id", None) or objeto.creado_por_id


def validar_responsable(docente, carrera):
    if not docente.is_active or not es_docente_de_area(docente, carrera):
        raise ValidationError("El responsable debe ser un docente activo con acceso a la carrera seleccionada.")


def validar_carreras(perfiles, carrera, curso, *, permitir_inactivos=False):
    from .models import Curso
    for perfil in perfiles:
        if perfil.user_FK.is_superuser or (not permitir_inactivos and not perfil.user_FK.is_active) or not perfil.position_FK or perfil.position_FK.permission_code != "RESTRICTED":
            raise ValidationError("Solo se admiten alumnos activos con perfil.")
        otras = Curso.objects.filter(estudiantes=perfil.user_FK).exclude(pk=curso.pk).exclude(carrera="").exclude(carrera=carrera)
        if perfil.carrera not in ("", carrera) or otras.exists():
            raise ValidationError(f"{perfil.user_FK.username} pertenece a otra carrera. No se modificó la matrícula.")


@transaction.atomic
def preparar_matricula(curso, usuarios):
    from .models import Curso
    curso = Curso.objects.select_for_update().get(pk=curso.pk)
    if curso.carrera not in Carrera.values:
        raise ValidationError("Clasifica primero la carrera del curso desde Configurar sección.")
    perfiles = list(Profile.objects.select_for_update(of=("self",)).filter(user_FK_id__in=usuarios).select_related("user_FK", "position_FK").order_by("pk"))
    if len(perfiles) != len(set(usuarios)):
        raise ValidationError("Todos los alumnos deben tener perfil.")
    validar_carreras(perfiles, curso.carrera, curso)
    Profile.objects.filter(pk__in=[p.pk for p in perfiles], carrera="").update(carrera=curso.carrera)


@transaction.atomic
def configurar_curso(curso, *, carrera, responsable, actor, version):
    from .models import Curso
    if not es_administrador(actor):
        raise ValidationError("La configuración de carrera y responsable requiere administración.")
    actual = Curso.objects.select_for_update().get(pk=curso.pk)
    if actual.asignacion_version != version:
        raise ValidationError("La sección cambió en otra pestaña. Recarga antes de guardar.")
    if carrera not in Carrera.values:
        raise ValidationError("Selecciona Farmacia o Enfermería.")
    validar_responsable(responsable, carrera)
    # La primera clasificación es explícita; una carrera ya establecida se conserva.
    if actual.carrera and actual.carrera != carrera:
        raise ValidationError("La carrera de una sección clasificada no puede cambiarse. Crea otra sección para la otra carrera.")
    perfiles = list(Profile.objects.select_for_update(of=("self",)).filter(user_FK__in=actual.estudiantes.all()).select_related("user_FK", "position_FK").order_by("pk"))
    if len(perfiles) != actual.estudiantes.count():
        raise ValidationError("Hay matrículas sin perfil; revisa los alumnos antes de clasificar.")
    if carrera == Carrera.ENFERMERIA and actual.recetas_farmatef.exists():
        raise ValidationError("Esta sección tiene recetas de Farmacia. Revisa sus actividades antes de clasificarla.")
    if carrera == Carrera.FARMACIA and (actual.actividades.exists() or actual.casos_simulacion.exists()):
        raise ValidationError("Esta sección tiene actividades clínicas. Revisa sus actividades antes de clasificarla.")
    validar_carreras(perfiles, carrera, actual, permitir_inactivos=True)
    Profile.objects.filter(pk__in=[p.pk for p in perfiles], carrera="").update(carrera=carrera)
    actual.carrera = carrera
    actual.responsable = responsable
    from django.db.models import F
    from django.utils import timezone
    if not Curso.objects.filter(pk=actual.pk, asignacion_version=version).update(carrera=carrera, responsable=responsable, asignacion_version=F("asignacion_version") + 1, actualizado_en=timezone.now()):
        raise ValidationError("La sección cambió; vuelve a intentarlo.")
    return actual
