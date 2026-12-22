from django.core.exceptions import PermissionDenied
from django.contrib.auth import logout
from django.conf import settings
from django.shortcuts import redirect
from django.utils import timezone
from django.utils.cache import add_never_cache_headers
from django.utils.deprecation import MiddlewareMixin

from .areas import area_de_ruta
from .permissions import cargo, es_docente_de_area, es_estudiante_de_area, es_administrador


RUTAS_DEL_TALLER = {
    "estudiante_casos", "modulo", "etapa", "enfermeria_inicio", "enfermeria_historial",
    "enfermeria_registro", "enfermeria_imprimir", "enfermeria_pdf", "dau_inicio", "dau_historial",
    "dau_registro", "dau_pdf", "dau_eliminar", "enfermeria_eliminar", "solicitud_laboratorio", "historial_laboratorio",
    "orden_laboratorio_pdf", "etiquetas_orden_laboratorio", "etiquetas_laboratorio",
}


class AreaDocenteMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.user.is_authenticated and (
            "participacion_taller" in request.session or
            (request.user.get_username().startswith("taller-sim-") and not request.user.has_usable_password())
        ):
            return self.limitar_taller(request)
        area = area_de_ruta(request.resolver_match)
        if area and cargo(request.user) == "RESTRICTED" and not es_administrador(request.user) and not es_estudiante_de_area(request.user, area):
            raise PermissionDenied("Este módulo no corresponde a tu carrera. Solicita a tu docente que revise tu sección si necesitas ayuda.")
        if area and cargo(request.user) == "MANAGER" and not es_docente_de_area(request.user, area):
            raise PermissionDenied("Tu área docente no permite acceder a este módulo.")
        return None

    def process_response(self, request, response):
        if getattr(request, "taller_clinico", None) is not None:
            add_never_cache_headers(response)
        return response

    def limitar_taller(self, request):
        from CliniTensSimulacionApp.models import ParticipanteTaller

        ruta = request.resolver_match
        if ruta.view_name == "account_logout":
            return None
        participante = ParticipanteTaller.objects.select_related("taller").filter(
            pk=request.session.get("participacion_taller"), usuario=request.user,
            taller__cerrado_en__isnull=True, taller__vence_en__gt=timezone.now(), taller__caso__publicado=True,
        ).first()
        if not participante or not getattr(settings, "CLINITENS_TALLER_INVITADOS", False):
            logout(request)
            if ruta.view_name == "clinitens_simulacion:taller_ingreso":
                return None
            return redirect("clinitens_simulacion:taller_ingreso")
        if ruta.view_name == "clinitens_simulacion:taller_ingreso":
            return redirect("clinitens_simulacion:estudiante_casos")
        if ruta.view_name == "clinitens" and request.method in {"GET", "HEAD"}:
            return redirect("clinitens_simulacion:estudiante_casos")
        if ruta.namespace != "clinitens_simulacion" or ruta.url_name not in RUTAS_DEL_TALLER:
            raise PermissionDenied("Tu acceso temporal corresponde únicamente al taller clínico.")
        request.taller_clinico = participante.taller
        return None
