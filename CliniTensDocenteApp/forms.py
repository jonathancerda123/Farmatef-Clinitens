from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django_ckeditor_5.widgets import CKEditor5Widget

from .models import CasoClinico, CodigoActividad, Paciente, ResultadoDiagnostico, Curso
from .validators import normalizar_rut
from pathlib import Path
from core.permissions import objetos_del_docente, es_administrador
from UsuarioApp.models import Carrera
from .academico import responsable_id, validar_responsable
from core.html import sanitizar_html
from .upload_validation import validar_archivo
from django.utils.text import get_valid_filename


class RestaurarAdjuntoForm(forms.Form):
    archivo = forms.FileField(label="Archivo original", validators=[validar_archivo])

    def __init__(self, *args, nombre_esperado, **kwargs):
        super().__init__(*args, **kwargs)
        self.nombre_esperado = nombre_esperado

    def clean_archivo(self):
        archivo = self.cleaned_data["archivo"]
        if get_valid_filename(archivo.name) != self.nombre_esperado:
            raise ValidationError("Selecciona el archivo original con el nombre indicado.")
        return archivo


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    widget = MultipleFileInput

    def clean(self, data, initial=None):
        if not data:
            return []

        if not isinstance(data, (list, tuple)):
            data = [data]

        return [
            super(MultipleFileField, self).clean(archivo, initial) for archivo in data
        ]


INPUT = "mt-1 block w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 shadow-none outline-hidden transition focus:border-brand-600 focus:ring-2 focus:ring-brand-200"


class BaseTailwindForm(forms.ModelForm):
    def __init__(self, *args, actor=None, **kwargs):
        super().__init__(*args, **kwargs)
        for nombre, modelo in [("paciente", Paciente), ("caso_clinico", CasoClinico), ("curso", Curso)]:
            if nombre in self.fields:
                self.fields[nombre].queryset = objetos_del_docente(modelo.objects.all(), actor) if actor else modelo.objects.none()

        for field in self.fields.values():

            # No reemplazar la clase que CKEditor necesita para inicializarse.
            if isinstance(field.widget, CKEditor5Widget):
                clases_actuales = field.widget.attrs.get("class", "")
                field.widget.attrs["class"] = (
                    f"{clases_actuales} django_ckeditor_5".strip()
                )
                continue

            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = (
                    "h-4 w-4 rounded border-slate-300 "
                    "text-brand-600 focus:ring-brand-500"
                )
            else:
                field.widget.attrs["class"] = INPUT
                field.widget.attrs.setdefault("placeholder", field.label)


class CasoClinicoForm(BaseTailwindForm):
    contenido_version = forms.IntegerField(min_value=1, required=False, widget=forms.HiddenInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["contenido_version"].required = True
            self.fields["contenido_version"].initial = self.instance.contenido_version

    archivos = MultipleFileField(
        required=False,
        widget=MultipleFileInput(
            attrs={
                "multiple": True,
                "accept": ".jpg,.jpeg,.png,.webp,.mp4,.mov,.webm,.pdf",
            }
        ),
    )

    class Meta:
        model = CasoClinico
        fields = ["titulo", "contenido"]

        widgets = {
            "titulo": forms.TextInput(
                attrs={
                    "maxlength": 150,
                    "placeholder": "Ej.: Crisis asmática en paciente adulto",
                }
            ),
            "contenido": CKEditor5Widget(
                attrs={
                    "class": "django_ckeditor_5",
                },
                config_name="extends",
            ),
        }

    def clean_archivos(self):
        archivos = self.cleaned_data.get("archivos", [])
        for archivo in archivos:
            validar_archivo(archivo)
        return archivos

    def clean_contenido(self):
        return sanitizar_html(self.cleaned_data["contenido"])


class CodigoActividadForm(BaseTailwindForm):
    class Meta:
        model = CodigoActividad
        fields = ["codigo", "caso_clinico", "curso"]
        widgets = {
            "codigo": forms.TextInput(
                attrs={
                    "maxlength": 30,
                    "placeholder": "Automático o código personalizado",
                    "style": "text-transform:uppercase",
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["codigo"].required = False

    def clean_codigo(self):
        return self.cleaned_data["codigo"].upper().strip()

    def clean(self):
        cleaned = super().clean()
        caso, curso = cleaned.get("caso_clinico"), cleaned.get("curso")
        if curso and curso.carrera == Carrera.FARMACIA:
            raise ValidationError("Las fichas clínicas requieren una sección de Enfermería.")
        if caso and curso:
            docente = get_user_model().objects.get(pk=responsable_id(curso))
            if not objetos_del_docente(CasoClinico.objects.filter(pk=caso.pk), docente).exists():
                raise ValidationError("El responsable de la sección debe tener acceso al caso clínico.")
        return cleaned


class PacienteForm(BaseTailwindForm):
    archivos = MultipleFileField(
        required=False,
        widget=MultipleFileInput(
            attrs={
                "multiple": True,
                "accept": ".jpg,.jpeg,.png,.webp,.mp4,.mov,.webm,.pdf",
            }
        ),
    )

    class Meta:
        model = Paciente
        fields = [
            "rut",
            "nombre_completo",
            "fecha_nacimiento",
            "sexo",
            "edad",
            "ciudad_comuna",
            "centro_atencion",
            "diagnostico_1",
            "diagnostico_2",
            "observaciones",
        ]
        widgets = {
            "rut": forms.TextInput(
                attrs={
                    "placeholder": "Ej.: 12.345.678-9",
                    "data-rut": "true",
                    "maxlength": 12,
                }
            ),
            "fecha_nacimiento": forms.DateInput(attrs={"type": "date"}),
            "observaciones": forms.Textarea(attrs={"rows": 4, "maxlength": 1500}),
        }

    def clean_rut(self):
        return normalizar_rut(self.cleaned_data["rut"])

    def clean_archivos(self):
        archivos = self.cleaned_data.get("archivos", [])
        for archivo in archivos:
            validar_archivo(archivo)
        return archivos


class ResultadoDiagnosticoForm(BaseTailwindForm):
    def clean_archivo(self):
        return validar_archivo(self.cleaned_data.get("archivo"))

    def clean(self):
        cleaned = super().clean()
        paciente, caso = cleaned.get("paciente"), cleaned.get("caso_clinico")
        if paciente and caso and paciente.creado_por_id != caso.creado_por_id:
            raise ValidationError("El paciente y el caso deben pertenecer al mismo docente.")
        return cleaned

    class Meta:
        model = ResultadoDiagnostico
        fields = [
            "paciente",
            "caso_clinico",
            "categoria",
            "nombre_examen",
            "fecha",
            "hora",
            "publicacion",
            "archivo",
            "observaciones",
        ]
        widgets = {
            "fecha": forms.DateInput(attrs={"type": "date"}),
            "hora": forms.TimeInput(attrs={"type": "time"}),
            "observaciones": forms.Textarea(attrs={"rows": 4, "maxlength": 2000}),
            "archivo": forms.ClearableFileInput(
                attrs={"accept": ".jpg,.jpeg,.png,.webp,.pdf"}
            ),
        }


class CursoForm(forms.ModelForm):
    carrera = forms.ChoiceField(label="Carrera", choices=[("", "Selecciona una carrera"), *Carrera.choices])

    class Meta:
        model = Curso
        fields = ["nombre", "carrera"]

    def __init__(self, *args, actor=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.actor = actor
        if actor and not es_administrador(actor):
            area = getattr(getattr(actor, "profile", None), "area_docente", "")
            self.fields["carrera"].choices = [("", "Selecciona una carrera")] + [(k, v) for k, v in Carrera.choices if area in (k, "AMBOS")]
        for field in self.fields.values():
            field.widget.attrs["class"] = INPUT

    def clean_carrera(self):
        carrera = self.cleaned_data["carrera"]
        if self.actor:
            validar_responsable(self.actor, carrera)
        return carrera


class ResponsableCasoForm(forms.Form):
    asignacion_version = forms.IntegerField(min_value=1, widget=forms.HiddenInput)
    responsable = forms.ModelChoiceField(label="Docente responsable", queryset=get_user_model().objects.none())

    def __init__(self, *args, carrera="ENFERMERIA", **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["responsable"].queryset = get_user_model().objects.filter(
            is_active=True, is_superuser=False, profile__position_FK__permission_code="MANAGER",
            profile__area_docente__in=[carrera, "AMBOS"],
        ).order_by("first_name", "last_name", "username")
        self.fields["responsable"].widget.attrs["class"] = INPUT
        self.fields["responsable"].label_from_instance = lambda u: f"{u.get_full_name() or u.username} (@{u.username})"


class ColaboracionCasoForm(forms.Form):
    asignacion_version = forms.IntegerField(min_value=1, widget=forms.HiddenInput)
    responsable = forms.ModelChoiceField(label="Responsable principal (administrador)", queryset=get_user_model().objects.none())
    docentes_colaboradores = forms.ModelMultipleChoiceField(
        label="Docentes colaboradores", queryset=get_user_model().objects.none(), required=False,
        widget=forms.CheckboxSelectMultiple,
        help_text="Podrán consultar, editar el mismo caso y usarlo en sus actividades. Desmarca un docente para retirar su acceso al catálogo; sus actividades y evaluaciones anteriores se conservan.",
    )

    def __init__(self, *args, **kwargs):
        from django.db.models import Q
        super().__init__(*args, **kwargs)
        self.fields["responsable"].queryset = get_user_model().objects.filter(is_active=True).filter(
            Q(is_superuser=True) | Q(profile__position_FK__permission_code__iexact="ADMIN")
        ).distinct().order_by("first_name", "last_name", "username")
        self.fields["docentes_colaboradores"].queryset = get_user_model().objects.filter(
            is_active=True, is_superuser=False, profile__position_FK__permission_code__iexact="MANAGER",
            profile__area_docente__in=["ENFERMERIA", "AMBOS"],
        ).select_related("profile").order_by("first_name", "last_name", "username")
        self.fields["responsable"].widget.attrs["class"] = INPUT
        self.fields["docentes_colaboradores"].widget.attrs["class"] = "case-collaborators"
        self.fields["responsable"].label_from_instance = lambda u: f"{u.get_full_name() or u.username} (@{u.username})"
        self.fields["docentes_colaboradores"].label_from_instance = lambda u: f"{u.get_full_name() or u.username} (@{u.username}) · {u.profile.get_area_docente_display()}"

    def clean_docentes_colaboradores(self):
        docentes = self.cleaned_data["docentes_colaboradores"]
        if docentes.count() > 50:
            raise ValidationError("Selecciona como máximo 50 docentes colaboradores.")
        return docentes


class ConfigurarCursoForm(ResponsableCasoForm):
    carrera = forms.ChoiceField(label="Carrera", choices=[("", "Selecciona una carrera"), *Carrera.choices], widget=forms.Select(attrs={"class": INPUT}))

    def __init__(self, *args, curso, **kwargs):
        data = args[0] if args else None
        carrera = data.get("carrera", "") if data is not None else curso.carrera
        super().__init__(*args, carrera=carrera, **kwargs)
        self.order_fields(["carrera", "responsable", "asignacion_version"])
        # Compatibilidad validada en servidor, sin ocultar docentes al cambiar la carrera.
        self.fields["responsable"].queryset = get_user_model().objects.filter(is_active=True, is_superuser=False, profile__position_FK__permission_code="MANAGER").order_by("username")

    def clean(self):
        data = super().clean()
        if data.get("responsable") and data.get("carrera"):
            validar_responsable(data["responsable"], data["carrera"])
        return data


class DocenteColaboradorChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        nombre = obj.get_full_name() or obj.username
        return f"{nombre} (@{obj.username})"


class CursoColaboradorForm(forms.Form):
    docente = DocenteColaboradorChoiceField(
        queryset=get_user_model().objects.none(),
        label="Docente colaborador",
        empty_label="Selecciona un docente",
    )

    def __init__(self, *args, curso, **kwargs):
        super().__init__(*args, **kwargs)
        User = get_user_model()
        ya_asignados = curso.docentes_colaboradores.values_list("pk", flat=True)
        self.fields["docente"].queryset = (
            User.objects.filter(
                is_active=True,
                profile__position_FK__permission_code="MANAGER",
                profile__area_docente__in=["FARMACIA", "AMBOS"],
            )
            .exclude(pk=responsable_id(curso))
            .exclude(pk__in=ya_asignados)
            .select_related("profile", "profile__position_FK")
            .order_by("first_name", "last_name", "username")
        )
        self.fields["docente"].widget.attrs["class"] = INPUT
        if not self.fields["docente"].queryset.exists():
            self.fields["docente"].help_text = (
                "No hay otros docentes activos disponibles para agregar."
            )


class ImportarEstudiantesExcelForm(forms.Form):
    archivo = forms.FileField(
        label="Archivo Excel",
        widget=forms.ClearableFileInput(
            attrs={
                "class": INPUT,
                "accept": ".xlsx",
            }
        ),
    )

    def clean_archivo(self):
        archivo = self.cleaned_data["archivo"]

        if Path(archivo.name).suffix.lower() != ".xlsx":
            raise ValidationError(
                "Debes seleccionar un archivo Excel con extensión .xlsx."
            )

        if archivo.size > 5 * 1024 * 1024:
            raise ValidationError("El archivo no puede superar los 5 MB.")

        return archivo
