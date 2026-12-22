from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from decimal import Decimal
from uuid import uuid4
import re
from CliniTensDocenteApp.models import Curso
from core.permissions import cursos_visibles_para_docente
from .catalogo_laboratorio import clave_tubo
from .models import CasoSimulacion


def normalizar_codigo_sim(codigo):
    codigo = codigo.strip().upper()
    if re.fullmatch(r"SIM-[0-9]{1,2}\.[0-9]{3}\.[0-9]{3}-[0-9K]", codigo):
        return codigo.replace(".", "")
    return codigo


class SolicitudLaboratorioForm(forms.Form):
    examenes = forms.MultipleChoiceField(required=True, widget=forms.CheckboxSelectMultiple)
    prioridad = forms.ChoiceField(choices=[("RUTINA", "Rutina"), ("URGENTE", "Urgente"), ("STAT", "Prioritaria (STAT)")])
    observaciones = forms.CharField(required=False, max_length=1000, widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Indicaciones educativas u observaciones ficticias"}))

    def __init__(self, *args, catalogo, **kwargs):
        self.catalogo = catalogo
        choices = [(str(row["id"]), row["examen"]) for row in catalogo]
        super().__init__(*args, **kwargs)
        self.fields["examenes"].choices = choices

    def clean_examenes(self):
        values = self.cleaned_data["examenes"]
        if len(values) > 30 or len(values) != len(set(values)):
            raise ValidationError("Selecciona hasta 30 exámenes distintos por solicitud.")
        available = {str(row.get("id")) for row in self.catalogo}
        if not set(values).issubset(available):
            raise ValidationError("La selección contiene exámenes que no están en el catálogo de este caso.")
        return values


class SeleccionTubosLaboratorioForm(forms.Form):
    def __init__(self, *args, examenes, catalogo, **kwargs):
        super().__init__(*args, **kwargs)
        self.examenes = examenes
        opciones = sorted({examen["tubo"] for examen in catalogo}, key=str.casefold)
        for examen in examenes:
            self.fields[str(examen["id"])] = forms.ChoiceField(
                label=f'Tubo para {examen["examen"]}',
                choices=[("", "Selecciona un tubo"), *((tubo, tubo) for tubo in opciones)],
            )

    def clean(self):
        datos = super().clean()
        for examen in self.examenes:
            clave = str(examen["id"])
            if clave in datos and datos[clave] != examen["tubo"]:
                self.add_error(clave, "Revisa la elección del tubo para este examen de práctica.")
        return datos


class OrdenTubosLaboratorioForm(forms.Form):
    def __init__(self, *args, tubos, **kwargs):
        super().__init__(*args, **kwargs)
        opciones = [("", "Selecciona una posición"), *((i, str(i)) for i in range(1, len(tubos) + 1))]
        if len(tubos) > 1:
            for tubo in tubos:
                self.fields[tubo["id"]] = forms.TypedChoiceField(
                    label=f'{tubo["tubo"]} · {tubo["muestra"]}', choices=opciones, coerce=int,
                )

    def clean(self):
        datos = super().clean()
        if not self.errors and len(set(datos.values())) != len(datos):
            raise ValidationError("Asigna una posición distinta a cada tubo.")
        return datos


class CasoSimulacionForm(forms.ModelForm):
    class Meta:
        model = CasoSimulacion
        fields = ["curso", "titulo", "resumen"]
        widgets = {
            "resumen": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, actor, **kwargs):
        super().__init__(*args, **kwargs)
        self.actor = actor
        self.fields["curso"].queryset = cursos_visibles_para_docente(
            Curso.objects.all(), actor
        ).exclude(carrera="FARMACIA")
    def save(self, commit=True):
        caso = super().save(commit=False)
        caso.creado_por = self.actor
        if commit:
            caso.save()
        return caso


class ContenidoDAUDocenteForm(forms.ModelForm):
    class Meta:
        model = CasoSimulacion
        fields = [
            "paciente_codigo", "paciente_nombre", "paciente_sexo", "paciente_edad",
            "paciente_fecha_nacimiento", "paciente_comuna", "paciente_antecedentes",
            "escenario_dau",
        ]
        widgets = {
            "paciente_fecha_nacimiento": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
            "paciente_antecedentes": forms.Textarea(attrs={"rows": 3}),
            "escenario_dau": forms.Textarea(attrs={"rows": 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in (
            "paciente_codigo", "paciente_nombre", "paciente_sexo", "paciente_edad",
            "paciente_fecha_nacimiento", "paciente_comuna",
        ):
            self.fields[name].required = True
        self.fields["paciente_codigo"].help_text = "Código inventado, por ejemplo SIM-PAC-001. No uses RUT."
        self.fields["paciente_antecedentes"].help_text = "Escribe solo antecedentes ficticios para este ejercicio."
        if "escenario_dau" in self.fields:
            self.fields["escenario_dau"].label = "Proceso de atención de urgencia"
            self.fields["escenario_dau"].help_text = "Describe el escenario educativo que verá el estudiante."

    def clean_paciente_codigo(self):
        codigo = normalizar_codigo_sim(self.cleaned_data["paciente_codigo"])
        if not re.fullmatch(r"SIM-[A-Z0-9-]{3,20}", codigo):
            raise ValidationError("Usa un código ficticio que comience con SIM-, por ejemplo SIM-PAC-001.")
        duplicado = CasoSimulacion.objects.filter(paciente_codigo__iexact=codigo).exclude(pk=self.instance.pk)
        if duplicado.exists():
            raise ValidationError("Ese código SIM ya está asignado a otro caso.")
        return codigo

    def clean_paciente_edad(self):
        edad = self.cleaned_data["paciente_edad"]
        if edad is not None and edad > 120:
            raise ValidationError("Ingresa una edad de hasta 120 años para el escenario ficticio.")
        return edad


class PacienteEnfermeriaDocenteForm(ContenidoDAUDocenteForm):
    """Comparte los datos y validación SIM sin editar el escenario DAU."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["paciente_codigo"].help_text = (
            "Usa un código inventado que empiece por SIM-, por ejemplo SIM-00000482-0."
        )
        self.fields["paciente_fecha_nacimiento"].widget.format = "%Y-%m-%d"
        self.fields["paciente_antecedentes"].label = "Antecedentes disponibles para el estudiante"
        self.fields["paciente_antecedentes"].help_text = "Describe los antecedentes ficticios que el estudiante conocerá al abrir el paciente."
        self.fields["paciente_nombre"].widget.attrs["placeholder"] = "Nombre del paciente de práctica"

    class Meta(ContenidoDAUDocenteForm.Meta):
        fields = [
            "paciente_codigo", "paciente_nombre", "paciente_sexo", "paciente_edad",
            "paciente_fecha_nacimiento", "paciente_comuna", "paciente_antecedentes",
        ]
        labels = {
            "paciente_codigo": "Código del paciente SIM", "paciente_nombre": "Nombre ficticio",
            "paciente_sexo": "Sexo", "paciente_edad": "Edad",
            "paciente_fecha_nacimiento": "Fecha de nacimiento ficticia",
            "paciente_comuna": "Comuna", "paciente_antecedentes": "Antecedentes del escenario",
        }


class RegistroEnfermeriaForm(forms.Form):
    version = forms.IntegerField(min_value=1, widget=forms.HiddenInput)
    accion = forms.ChoiceField(choices=[("guardar", "Guardar borrador"), ("finalizar", "Finalizar atención")])
    cuidados = forms.CharField(
        label="Cuidados realizados", max_length=5000, required=False,
        help_text="Describe los cuidados o procedimientos que realizaste en el taller.",
        widget=forms.Textarea(attrs={"rows": 7, "class": "input", "placeholder": "Registra lo que realizaste en la simulación"}),
    )
    observaciones = forms.CharField(
        label="Observaciones", max_length=2000, required=False,
        help_text="Agrega lo observado durante la práctica; usa solo datos ficticios.",
        widget=forms.Textarea(attrs={"rows": 4, "class": "input"}),
    )

    def clean(self):
        data = super().clean()
        if data.get("accion") == "finalizar" and not self.errors and not (data["cuidados"] or data["observaciones"]):
            raise ValidationError("Escribe al menos un cuidado o una observación antes de finalizar.")
        return data


class SeguimientoEnfermeriaForm(forms.Form):
    curso = forms.ModelChoiceField(queryset=Curso.objects.none(), required=False, empty_label="Todos los cursos")
    estudiante = forms.CharField(label="Estudiante", required=False, max_length=150)
    estado = forms.ChoiceField(required=False, choices=[
        ("", "Todos los estados"), ("borrador", "Borrador"), ("finalizada", "Finalizada"),
    ])

    def __init__(self, *args, cursos, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["curso"].queryset = cursos.order_by("nombre", "pk")


class ContenidoLaboratorioDocenteForm(forms.ModelForm):
    ordenes = forms.CharField(
        label="Órdenes de exámenes",
        max_length=12000,
        widget=forms.Textarea(attrs={"rows": 7, "placeholder": "Hemograma ficticio | Sangre total | Tubo morado\nPerfil de demostración | Suero | Tubo amarillo"}),
        help_text="Una orden por línea: examen | muestra | tubo. Órdenes del mismo tubo se agrupan en una etiqueta.",
    )
    examenes_esperados = forms.CharField(
        required=False, max_length=4000, label="Exámenes esperados",
        help_text="Para corregir este caso, escribe un nombre exacto del catálogo por línea.",
        widget=forms.Textarea(attrs={"rows": 3}),
    )
    orden_esperado = forms.CharField(
        required=False, max_length=8000, label="Orden esperado de los tubos",
        help_text="Escribe un par muestra | tubo por línea en el orden de la pauta. Deja ambos campos vacíos si el ejercicio no tiene pauta.",
        widget=forms.Textarea(attrs={"rows": 3}),
    )

    class Meta:
        model = CasoSimulacion
        fields = ["escenario_laboratorio"]
        widgets = {"escenario_laboratorio": forms.Textarea(attrs={"rows": 6})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["escenario_laboratorio"].label = "Solicitud y contexto de laboratorio"
        self.fields["escenario_laboratorio"].help_text = "Contexto ficticio de la solicitud. No agregues interpretación diagnóstica ni rangos reales."
        self.fields["ordenes"].initial = "\n".join(
            f"{row.get('examen', '')} | {row.get('muestra', '')} | {row.get('tubo', '')}"
            for row in (self.instance.ordenes_laboratorio or [])
        )
        pauta = self.instance.pauta_laboratorio
        if pauta:
            nombres = {str(row["id"]): row.get("examen", "") for row in self.instance.ordenes_laboratorio if row.get("id")}
            self.fields["examenes_esperados"].initial = "\n".join(nombres.get(clave, "") for clave in pauta["examenes"])
            self.fields["orden_esperado"].initial = "\n".join(f'{row["muestra"]} | {row["tubo"]}' for row in pauta["tubos"])

    def clean_ordenes(self):
        lines = [line.strip() for line in self.cleaned_data["ordenes"].splitlines() if line.strip()]
        if not 1 <= len(lines) <= 30:
            raise ValidationError("Ingresa entre 1 y 30 órdenes ficticias.")
        previous = list(self.instance.ordenes_laboratorio or [])
        parsed = []
        for index, line in enumerate(lines):
            parts = [part.strip() for part in line.split("|", 2)]
            if len(parts) != 3 or any(not part for part in parts):
                raise ValidationError(f"La línea {index + 1} debe tener examen | muestra | tubo.")
            examen, muestra, tubo = parts
            if any(len(part) > 120 for part in parts):
                raise ValidationError(f"Los campos de la línea {index + 1} no pueden superar 120 caracteres.")
            match = next((
                row for row in previous
                if (row.get("examen", "").casefold(), row.get("muestra", "").casefold(), row.get("tubo", "").casefold())
                == (examen.casefold(), muestra.casefold(), tubo.casefold())
            ), None)
            if match:
                previous.remove(match)
            old_id = match.get("id") if match else None
            parsed.append({"id": old_id or uuid4().hex, "examen": examen, "muestra": muestra, "tubo": tubo})
        return parsed

    def clean(self):
        datos = super().clean()
        if self.errors:
            return datos
        nombres = [line.strip().casefold() for line in datos["examenes_esperados"].splitlines() if line.strip()]
        tubos = [line.strip() for line in datos["orden_esperado"].splitlines() if line.strip()]
        if not nombres and not tubos:
            datos["pauta"] = {}
            return datos
        if not nombres or not tubos or len(nombres) != len(set(nombres)):
            raise ValidationError("Indica los exámenes esperados sin repetir y el orden de sus tubos, o deja ambos campos vacíos.")
        filas = {
            nombre: [row for row in datos["ordenes"] if row["examen"].casefold() == nombre]
            for nombre in nombres
        }
        if any(len(coincidencias) != 1 for coincidencias in filas.values()):
            self.add_error("examenes_esperados", "Cada nombre debe corresponder a un solo examen del catálogo.")
            return datos
        esperados = [filas[nombre][0] for nombre in nombres]
        grupos = {clave_tubo(row["muestra"], row["tubo"]): row for row in esperados}
        secuencia = []
        for tubo in tubos:
            partes = tubo.split("|")
            if len(partes) != 2:
                self.add_error("orden_esperado", "Usa el formato muestra | tubo en cada línea.")
                return datos
            secuencia.append(clave_tubo(*partes))
        if len(secuencia) != len(grupos) or set(secuencia) != set(grupos):
            self.add_error("orden_esperado", "Incluye cada tubo de los exámenes esperados exactamente una vez.")
            return datos
        datos["pauta"] = {
            "examenes": [str(row["id"]) for row in esperados],
            "tubos": [{"muestra": grupos[clave]["muestra"], "tubo": grupos[clave]["tubo"]} for clave in secuencia],
        }
        return datos

    def save(self):
        self.instance.escenario_laboratorio = self.cleaned_data["escenario_laboratorio"]
        self.instance.ordenes_laboratorio = self.cleaned_data["ordenes"]
        self.instance.pauta_laboratorio = self.cleaned_data["pauta"]
        self.instance.save(update_fields=["escenario_laboratorio", "ordenes_laboratorio", "pauta_laboratorio", "actualizado_en"])
        return self.instance


class ContenidoDiagnosticoDocenteForm(forms.Form):
    documentos = forms.CharField(
        label="Resultados e informes del Centro de Apoyo Diagnóstico",
        help_text="Una entrada por línea: categoría | título | contenido. Categorías: laboratorio, imagen, ECG, informe.",
        max_length=18000,
        widget=forms.Textarea(attrs={"rows": 9, "placeholder": "laboratorio | Panel de demostración | Resultado ficticio sin interpretación\nimagen | Radiografía simulada | Representación educativa: descripción ficticia\nECG | Trazado de práctica | Registro simulado para revisión\ninforme | Informe de apoyo | Contenido ficticio"}),
    )

    def __init__(self, *args, instance, **kwargs):
        self.instance = instance
        initial = kwargs.pop("initial", {})
        initial.setdefault("documentos", "\n".join(
            f"{row.get('tipo', '')} | {row.get('titulo', '')} | {row.get('contenido', '')}"
            for row in (instance.documentos_diagnosticos or [])
        ))
        super().__init__(*args, initial=initial, **kwargs)

    def clean_documentos(self):
        lines = [line.strip() for line in self.cleaned_data["documentos"].splitlines() if line.strip()]
        if not 1 <= len(lines) <= 30:
            raise ValidationError("Ingresa entre 1 y 30 resultados o informes ficticios.")
        previous = list(self.instance.documentos_diagnosticos or [])
        parsed = []
        allowed = {"laboratorio", "imagen", "ecg", "informe"}
        for index, line in enumerate(lines):
            parts = [part.strip() for part in line.split("|", 2)]
            if len(parts) != 3 or any(not part for part in parts):
                raise ValidationError(f"La línea {index + 1} debe tener categoría | título | contenido.")
            tipo, titulo, contenido = parts
            tipo = tipo.casefold()
            if tipo not in allowed:
                raise ValidationError(f"La categoría de la línea {index + 1} debe ser laboratorio, imagen, ECG o informe.")
            if len(titulo) > 150 or len(contenido) > 1500:
                raise ValidationError(f"El título o contenido de la línea {index + 1} supera el límite permitido.")
            match = next((
                row for row in previous
                if (row.get("tipo", "").casefold(), row.get("titulo", "").casefold(), row.get("contenido", "").casefold())
                == (tipo, titulo.casefold(), contenido.casefold())
            ), None)
            if match:
                previous.remove(match)
            old_id = match.get("id") if match else None
            parsed.append({"id": old_id or uuid4().hex, "tipo": tipo, "titulo": titulo, "contenido": contenido})
        return parsed

    def save(self):
        self.instance.documentos_diagnosticos = self.cleaned_data["documentos"]
        self.instance.save(update_fields=["documentos_diagnosticos", "actualizado_en"])
        return self.instance


class DatosDAUForm(forms.Form):
    pa_sistolica = forms.DecimalField(label="PA Sistólica (mmHg)", required=False, max_digits=6, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("400"))])
    pa_diastolica = forms.DecimalField(label="PA Diastólica (mmHg)", required=False, max_digits=6, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("300"))])
    frecuencia_cardiaca = forms.DecimalField(label="FC (lpm)", required=False, max_digits=6, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("500"))])
    frecuencia_respiratoria = forms.DecimalField(label="FR (rpm)", required=False, max_digits=6, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("200"))])
    temperatura = forms.DecimalField(label="Temperatura (°C)", required=False, max_digits=5, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("60"))])
    saturacion_oxigeno = forms.DecimalField(label="Saturación O₂ (%)", required=False, max_digits=5, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("100"))])
    hgt = forms.DecimalField(label="HGT (mg/dL)", required=False, max_digits=7, decimal_places=2, validators=[MinValueValidator(Decimal("0")), MaxValueValidator(Decimal("2000"))])
    peso = forms.DecimalField(label="Peso (kg)", required=False, max_digits=6, decimal_places=2, validators=[MinValueValidator(Decimal("0.01")), MaxValueValidator(Decimal("700"))])
    talla = forms.DecimalField(label="Talla (cm)", required=False, max_digits=6, decimal_places=2, validators=[MinValueValidator(Decimal("1")), MaxValueValidator(Decimal("300"))])


class BuscarPacienteDAUForm(forms.Form):
    codigo = forms.CharField(
        label="Código ficticio del paciente",
        max_length=24,
        widget=forms.TextInput(attrs={"class": "input", "placeholder": "Ej.: SIM-PAC-001", "autocomplete": "off"}),
    )

    def clean_codigo(self):
        return normalizar_codigo_sim(self.cleaned_data["codigo"])


class BuscarPacienteEnfermeriaForm(BuscarPacienteDAUForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        field = self.fields["codigo"]
        field.label = "Identificador SIM del paciente"
        field.help_text = "Escribe el código que entregó tu docente, incluido el prefijo SIM-."
        field.widget.attrs["placeholder"] = "Ej.: SIM-00000482-0 o SIM-PAC-001"

    def clean_codigo(self):
        codigo = super().clean_codigo()
        if not re.fullmatch(r"SIM-[A-Z0-9-]{3,20}", codigo):
            raise ValidationError("Escribe un identificador de práctica que empiece por SIM-.")
        return codigo


class BuscarPacienteClinicoForm(BuscarPacienteEnfermeriaForm):
    destino = forms.ChoiceField(label="Abrir en", choices=[
        ("laboratorio", "Laboratorio Clínico"), ("diagnostico", "Centro de Apoyo Diagnóstico"),
    ])

    def __init__(self, *args, destino=None, **kwargs):
        super().__init__(*args, **kwargs)
        if destino:
            field = self.fields["destino"]
            field.choices = [(valor, texto) for valor, texto in field.choices if valor == destino]
            field.initial = destino
            field.widget = forms.HiddenInput()


class ProcedimientoDAUForm(forms.Form):
    procedimiento = forms.CharField(label="Procedimiento realizado", max_length=200, widget=forms.TextInput(attrs={"placeholder": "Ej.: Registro educativo de la atención"}))
    observaciones = forms.CharField(label="Observaciones", required=False, max_length=1000, widget=forms.TextInput(attrs={"placeholder": "Detalles ficticios del procedimiento"}))
    responsable = forms.ChoiceField(label="Profesional responsable", choices=[("ESTUDIANTE", "Estudiante en simulación"), ("ENFERMERIA", "Enfermería (rol simulado)"), ("OTRO", "Otro rol simulado")])


class CierreDAUForm(forms.Form):
    motivo_consulta = forms.CharField(label="Motivo de consulta", required=False, max_length=1000, widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Describe el motivo dentro del escenario ficticio"}))
    antecedentes_relevantes = forms.CharField(label="Antecedentes relevantes", required=False, max_length=1500, widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Antecedentes ficticios del escenario"}))
    evaluacion_realizada = forms.CharField(label="Evaluación realizada", required=False, max_length=3000, widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Registra lo observado en la simulación"}))
    observaciones = forms.CharField(label="Observaciones", required=False, max_length=1500, widget=forms.Textarea(attrs={"rows": 3}))
    indicaciones_alta = forms.CharField(label="Indicaciones educativas de cierre", required=False, max_length=1500, widget=forms.Textarea(attrs={"rows": 3, "placeholder": "Solo contenido ficticio preparado para esta práctica"}))


class ResultadosLaboratorioForm(forms.Form):
    solicitud = forms.CharField(label="Solicitud ficticia de exámenes", max_length=1000, widget=forms.Textarea(attrs={"rows": 3}))
    resultados = forms.CharField(label="Resultados ficticios y unidades", max_length=3000, required=False, help_text="Un resultado por línea, por ejemplo: Examen de demostración: 12 u. No interpretes clínicamente el valor.", widget=forms.Textarea(attrs={"rows": 5}))

    def clean_resultados(self):
        lines = [line.strip() for line in self.cleaned_data["resultados"].splitlines() if line.strip()]
        if len(lines) > 30 or any(len(line) > 300 for line in lines):
            raise ValidationError("Ingresa hasta 30 resultados ficticios, de máximo 300 caracteres cada uno.")
        return lines


class EventoKardexForm(forms.Form):
    estado = forms.ChoiceField(label="Acción educativa", choices=[("ADMINISTRADO", "Marcar como registrado en la simulación"), ("OMITIDO", "Marcar como omitido en la simulación")])
    observacion = forms.CharField(label="Observación", max_length=500, required=False, widget=forms.Textarea(attrs={"rows": 2}))

    def __init__(self, *args, correccion=False, **kwargs):
        super().__init__(*args, **kwargs)
        if correccion:
            self.fields["observacion"].required = True
            self.fields["observacion"].help_text = "Explica el motivo de esta corrección; el registro anterior se conservará."
