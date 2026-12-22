from django.conf import settings

from UsuarioApp.models import AreaDocente
from .permissions import es_docente, es_docente_de_area, es_estudiante_de_area


def areas_docentes(request):
    return {
        "taller_invitados_habilitado": getattr(settings, "CLINITENS_TALLER_INVITADOS", False),
        "en_taller_clinico": getattr(request, "taller_clinico", None) is not None,
        "acceso_farmacia": es_estudiante_de_area(request.user, AreaDocente.FARMACIA) or es_docente_de_area(request.user, AreaDocente.FARMACIA),
        "acceso_enfermeria": es_estudiante_de_area(request.user, AreaDocente.ENFERMERIA) or es_docente_de_area(request.user, AreaDocente.ENFERMERIA),
        "gestion_docente": es_docente(request.user),
    }
