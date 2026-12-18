from datetime import timedelta
from hashlib import sha256
from uuid import uuid4

from django import forms
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.db.models import F
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.cache import never_cache
from django.views.generic import FormView

from CliniTensDocenteApp.models import Curso
from core.permissions import es_docente_de_area, objetos_del_docente
from core.codigos import ALFABETO_CODIGO, LONGITUD_CODIGO, generar_codigo_breve
from UsuarioApp.models import AreaDocente
from .models import CasoSimulacion, ParticipanteTaller, TallerClinico


def huella(codigo):
    return sha256(codigo.encode("ascii")).hexdigest()


class TallerHabilitadoMixin:
    def dispatch(self, request, *args, **kwargs):
        if not getattr(settings, "CLINITENS_TALLER_INVITADOS", False):
            raise Http404("El acceso temporal a talleres no está habilitado.")
        return super().dispatch(request, *args, **kwargs)


class TallerDocenteMixin(TallerHabilitadoMixin, LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return es_docente_de_area(self.request.user, AreaDocente.ENFERMERIA)

    def cursos(self):
        return objetos_del_docente(Curso.objects.all(), self.request.user)


class CrearTallerForm(forms.Form):
    caso = forms.ModelChoiceField(queryset=CasoSimulacion.objects.none(), label="Caso de práctica")

    def __init__(self, *args, cursos, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["caso"].queryset = CasoSimulacion.objects.filter(
            curso__in=cursos, publicado=True,
        ).exclude(paciente_codigo="").select_related("curso")


class IngresarTallerForm(forms.Form):
    codigo = forms.RegexField(
        rf"(?i)^(?:[{ALFABETO_CODIGO}]{{{LONGITUD_CODIGO}}}|[A-F0-9]{{16}})$",
        label="Código del taller", max_length=16,
        widget=forms.TextInput(attrs={"placeholder": "Código de 8 caracteres", "autocomplete": "off"}),
    )
    alias = forms.CharField(
        label="Alias para la práctica", max_length=50,
        help_text="Usa un alias ficticio que tu docente pueda reconocer. Ejemplo: Mesa 3.",
    )


@method_decorator(never_cache, name="dispatch")
class TallerGestionView(TallerDocenteMixin, FormView):
    form_class = CrearTallerForm
    template_name = "pages/clinitens/simulacion/taller_gestion.html"

    def get_form_kwargs(self):
        return {**super().get_form_kwargs(), "cursos": self.cursos()}

    def get_context_data(self, **kwargs):
        return {
            **super().get_context_data(**kwargs),
            "talleres": TallerClinico.objects.filter(caso__curso__in=self.cursos()).select_related("caso")[:30],
        }

    def form_valid(self, form):
        for _ in range(10):
            codigo = generar_codigo_breve()
            _, creado = TallerClinico.objects.get_or_create(
                huella_codigo=huella(codigo), defaults={
                    "caso": form.cleaned_data["caso"], "creado_por": self.request.user,
                    "vence_en": timezone.now() + timedelta(hours=2),
                },
            )
            if creado:
                self.request.session["codigo_taller_recien_creado"] = codigo
                return redirect("clinitens_simulacion:taller_gestion")
        form.add_error(None, "No se pudo generar un código disponible. Vuelve a intentarlo.")
        return self.form_invalid(form)

    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data(
            codigo_generado=request.session.pop("codigo_taller_recien_creado", None),
        ))


class TallerCerrarView(TallerDocenteMixin, View):
    def post(self, request, pk):
        taller = get_object_or_404(TallerClinico, pk=pk, caso__curso__in=self.cursos())
        TallerClinico.objects.filter(pk=taller.pk, cerrado_en__isnull=True).update(cerrado_en=timezone.now())
        messages.success(request, "Taller cerrado.")
        return redirect("clinitens_simulacion:taller_gestion")


@method_decorator(never_cache, name="dispatch")
class TallerIngresoView(TallerHabilitadoMixin, FormView):
    form_class = IngresarTallerForm
    template_name = "pages/clinitens/simulacion/taller_ingreso.html"

    def form_valid(self, form):
        if self.request.user.is_authenticated:
            form.add_error(None, "Cierra la sesión actual antes de entrar con un código de taller.")
            return self.form_invalid(form)

        ahora = timezone.now()
        codigo = form.cleaned_data["codigo"].upper()
        disponible = TallerClinico.objects.filter(
            huella_codigo=huella(codigo), cerrado_en__isnull=True, vence_en__gt=ahora,
            caso__publicado=True, ingresos__lt=40,
        )
        taller = disponible.first()
        with transaction.atomic():
            if not taller or not disponible.filter(pk=taller.pk).update(ingresos=F("ingresos") + 1):
                form.add_error("codigo", "Este código de taller no está disponible.")
                return self.form_invalid(form)
            usuario = get_user_model().objects.create_user(
                username=f"taller-sim-{uuid4().hex}", first_name=form.cleaned_data["alias"],
            )
            participante = ParticipanteTaller.objects.create(taller=taller, usuario=usuario)
            usuario.first_name = f"{usuario.first_name} · #{participante.pk}"
            usuario.save(update_fields=["first_name"])

        login(self.request, usuario, backend="django.contrib.auth.backends.ModelBackend")
        self.request.session["participacion_taller"] = participante.pk
        self.request.session.set_expiry(taller.vence_en)
        return redirect("clinitens_simulacion:estudiante_casos")
