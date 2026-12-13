from django import forms
from django.db.models import Q

from CliniTensDocenteApp.models import CodigoActividad
from core.permissions import cargo, es_administrador, es_docente


class IngresoFichaForm(forms.Form):
    codigo = forms.CharField(
        label="Código de actividad", max_length=30,
        widget=forms.TextInput(attrs={"placeholder": "Ej.: FCE-APS028-03", "autocomplete": "off"}),
    )

    def __init__(self, *args, actor=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.actor = actor

    def clean_codigo(self):
        if not self.actor or not self.actor.is_authenticated:
            raise forms.ValidationError("El código no está disponible para esta cuenta.")
        codigos = CodigoActividad.objects.filter(
            codigo__iexact=self.cleaned_data["codigo"], activo=True, creado_por__is_active=True,
        ).select_related("creado_por").order_by("pk")
        if not es_administrador(self.actor):
            codigos = codigos.filter(Q(curso__isnull=True) | Q(curso__estudiantes=self.actor)).distinct()
            if cargo(self.actor) == "MANAGER":
                codigos = codigos.filter(creado_por=self.actor)
        coincidencias = list(codigos[:2])
        if len(coincidencias) != 1 or not es_docente(coincidencias[0].creado_por):
            raise forms.ValidationError("El código no está disponible para esta cuenta.")
        return coincidencias[0]
