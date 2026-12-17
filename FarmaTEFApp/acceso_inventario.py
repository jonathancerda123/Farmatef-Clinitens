from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.utils import timezone
from django.utils.cache import add_never_cache_headers

from core.permissions import cargo, es_docente_de_area
from UsuarioApp.models import AreaDocente
from .models import PracticaInventario


def docente_inventario(usuario):
    return es_docente_de_area(usuario, AreaDocente.FARMACIA)


def practica_vigente(usuario, practica_id, *, bloquear=False):
    if cargo(usuario) != "RESTRICTED" or not practica_id:
        return None
    consulta = PracticaInventario.objects.filter(
        pk=practica_id, curso__estudiantes=usuario, cerrado_en__isnull=True,
        vence_en__gt=timezone.now(),
    )
    if bloquear:
        consulta = consulta.select_for_update(of=("self",))
    return consulta.first()


def comprobar_edicion(usuario, practica=None):
    if docente_inventario(usuario):
        return None
    vigente = practica_vigente(usuario, getattr(practica, "pk", None), bloquear=True)
    if vigente is None:
        raise PermissionDenied("La práctica de inventario ya no está abierta.")
    return vigente


class AccesoInventarioMixin(LoginRequiredMixin):
    login_url = "account_login"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        self.practica = None
        if not docente_inventario(request.user):
            if cargo(request.user) != "RESTRICTED":
                raise PermissionDenied
            self.practica = practica_vigente(request.user, request.session.get("practica_inventario"))
            if self.practica is None:
                request.session.pop("practica_inventario", None)
                if request.method != "GET":
                    raise PermissionDenied("La práctica de inventario ya no está abierta.")
                return redirect("farmatef:ingresar_inventario")
        response = super().dispatch(request, *args, **kwargs)
        add_never_cache_headers(response)
        return response
