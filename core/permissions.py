"""Permisos compartidos; nunca dependen del ID de un cargo."""
from django.db.models import Q
from UsuarioApp.models import AreaDocente


def cargo(usuario):
    if not usuario.is_authenticated or not usuario.is_active:
        return None
    perfil = getattr(usuario, "profile", None)
    return getattr(getattr(perfil, "position_FK", None), "permission_code", None)


def es_administrador(usuario):
    return bool(usuario.is_authenticated and usuario.is_active and
                (usuario.is_superuser or cargo(usuario) == "ADMIN"))


def es_docente(usuario):
    return es_administrador(usuario) or cargo(usuario) == "MANAGER"


def es_docente_de_area(usuario, area):
    if es_administrador(usuario):
        return True
    if cargo(usuario) != "MANAGER":
        return False
    return usuario.profile.area_docente in (area, AreaDocente.AMBOS)


def es_estudiante_de_area(usuario, area):
    return bool(cargo(usuario) == "RESTRICTED" and
                getattr(getattr(usuario, "profile", None), "carrera", "") == area and
                area in (AreaDocente.ENFERMERIA, AreaDocente.FARMACIA))


def objetos_del_docente(queryset, usuario, campo="creado_por"):
    if es_administrador(usuario):
        return queryset
    if cargo(usuario) == "MANAGER":
        partes = campo.split("__")
        modelo = queryset.model
        for parte in partes[:-1]:
            modelo = modelo._meta.get_field(parte).related_model
        if partes[-1] == "creado_por" and any(f.name == "responsable" for f in modelo._meta.fields):
            prefijo = "__".join(partes[:-1])
            prefijo = prefijo + "__" if prefijo else ""
            scope = Q(**{prefijo + "responsable": usuario}) | Q(**{prefijo + "responsable__isnull": True, campo: usuario})
            if modelo._meta.label == "CliniTensDocenteApp.CasoClinico" and es_docente_de_area(usuario, AreaDocente.ENFERMERIA):
                casos_compartidos = modelo.objects.filter(docentes_colaboradores=usuario).values("pk")
                scope |= Q(**{prefijo + "pk__in": casos_compartidos})
            scoped = queryset.filter(scope)
            if modelo._meta.model_name == "curso":
                area = usuario.profile.area_docente
                if area != "AMBOS":
                    scoped = scoped.filter(**{prefijo + "carrera__in": ["", area]})
            return scoped
        return queryset.filter(**{campo: usuario})
    return queryset.none()


def cursos_visibles_para_docente(queryset, usuario):
    """Cursos propios o compartidos explícitamente con un docente activo."""
    if es_administrador(usuario):
        return queryset
    if cargo(usuario) == "MANAGER":
        return queryset.filter(
            Q(responsable=usuario) | Q(responsable__isnull=True, creado_por=usuario) | Q(docentes_colaboradores=usuario)
        ).distinct()
    return queryset.none()


def recetas_visibles_para_docente(queryset, usuario):
    """Recetas propias sin curso y recetas vinculadas a cursos propios/compartidos."""
    if es_administrador(usuario):
        return queryset
    if es_docente_de_area(usuario, AreaDocente.FARMACIA):
        return queryset.filter(
            Q(curso__isnull=True, creado_por=usuario)
            | Q(curso__responsable=usuario)
            | Q(curso__responsable__isnull=True, curso__creado_por=usuario)
            | Q(curso__docentes_colaboradores=usuario)
        ).distinct()
    return queryset.none()
