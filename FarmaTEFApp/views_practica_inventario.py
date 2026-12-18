from datetime import timedelta

from django import forms
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.cache import add_never_cache_headers
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from CliniTensDocenteApp.models import Curso
from core.permissions import cargo, cursos_visibles_para_docente, es_administrador
from core.codigos import generar_codigo_breve
from .acceso_inventario import docente_inventario, practica_vigente
from .forms import INPUT
from .models import PracticaInventario


class AbrirPracticaForm(forms.Form):
    curso = forms.ModelChoiceField(queryset=Curso.objects.none(), widget=forms.Select(attrs={"class": INPUT}))
    minutos = forms.IntegerField(label="Duración (minutos)", min_value=1, max_value=1440, initial=60,
                                 widget=forms.NumberInput(attrs={"class": INPUT}))

    def __init__(self, *args, actor, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["curso"].queryset = cursos_visibles_para_docente(Curso.objects.all(), actor)


class GestionPracticaInventarioView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not docente_inventario(request.user):
            raise PermissionDenied
        response = super().dispatch(request, *args, **kwargs)
        add_never_cache_headers(response)
        return response

    def visibles(self, actor):
        practicas = PracticaInventario.objects.select_related("curso", "docente")
        return practicas if es_administrador(actor) else practicas.filter(docente=actor)

    def pagina(self, request, form):
        return render(request, "pages/farmatef/practicas_inventario.html", {
            "form": form, "practicas": self.visibles(request.user)[:50],
        })

    def get(self, request):
        return self.pagina(request, AbrirPracticaForm(actor=request.user))

    def post(self, request):
        if request.POST.get("accion") == "cerrar":
            try:
                practica_id = int(request.POST.get("practica", ""))
                if not 0 < practica_id < 2**63:
                    raise ValueError
            except (TypeError, ValueError):
                raise Http404("Práctica no disponible.")
            practica = get_object_or_404(self.visibles(request.user), pk=practica_id)
            PracticaInventario.objects.filter(pk=practica.pk, cerrado_en__isnull=True).update(cerrado_en=timezone.now())
            messages.success(request, "Práctica cerrada.")
            return redirect("farmatef:practicas_inventario")
        form = AbrirPracticaForm(request.POST, actor=request.user)
        if form.is_valid():
            for _ in range(10):
                _, creado = PracticaInventario.objects.get_or_create(
                    codigo=generar_codigo_breve(), defaults={
                        "curso": form.cleaned_data["curso"], "docente": request.user,
                        "vence_en": timezone.now() + timedelta(minutes=form.cleaned_data["minutos"]),
                    },
                )
                if creado:
                    messages.success(request, "Práctica abierta. Comparte el código con el curso.")
                    return redirect("farmatef:practicas_inventario")
            form.add_error(None, "No se pudo generar un código disponible. Vuelve a intentarlo.")
        return self.pagina(request, form)


class IngresarInventarioForm(forms.Form):
    codigo = forms.CharField(label="Código de práctica", max_length=12, widget=forms.TextInput(attrs={
        "class": INPUT, "autocomplete": "off", "placeholder": "Código de 8 caracteres",
    }))


class IngresarInventarioView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if cargo(request.user) != "RESTRICTED":
            raise PermissionDenied
        response = super().dispatch(request, *args, **kwargs)
        add_never_cache_headers(response)
        return response

    def get(self, request):
        if practica_vigente(request.user, request.session.get("practica_inventario")):
            return redirect("farmatef:inventario")
        return render(request, "pages/farmatef/ingresar_inventario.html", {"form": IngresarInventarioForm()})

    def post(self, request):
        form = IngresarInventarioForm(request.POST)
        if form.is_valid():
            candidata = PracticaInventario.objects.filter(codigo=form.cleaned_data["codigo"].strip().upper()).first()
            practica = practica_vigente(request.user, getattr(candidata, "pk", None))
            if practica:
                request.session["practica_inventario"] = practica.pk
                return redirect("farmatef:inventario")
            form.add_error("codigo", "Código no disponible para tu curso o práctica finalizada.")
        return render(request, "pages/farmatef/ingresar_inventario.html", {"form": form})
