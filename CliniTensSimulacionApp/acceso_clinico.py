"""Alcance de casos para alumnos matriculados y participantes de taller."""

from .models import CasoSimulacion


def taller_de_sesion(request):
    return getattr(request, "taller_clinico", None)


def casos_visibles_para_alumno(request):
    casos = CasoSimulacion.objects.filter(publicado=True)
    taller = taller_de_sesion(request)
    if taller is not None:
        return casos.filter(pk=taller.caso_id)
    return casos.filter(curso__estudiantes=request.user)
