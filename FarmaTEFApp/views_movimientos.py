from uuid import uuid4

from django import forms
from django.core import signing
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views import View

from .acceso_inventario import AccesoInventarioMixin, comprobar_edicion, docente_inventario
from .forms import INPUT, MedicamentoForm
from .inventario import inventario_visible
from .models import EdicionInventario, LoteInventario, Medicamento, MovimientoInventario
from .movimientos import mover_stock


class MovimientoForm(forms.Form):
    lote = forms.ModelChoiceField(queryset=LoteInventario.objects.none())
    sentido = forms.ChoiceField(choices=[("entrada", "Entrada"), ("salida", "Salida")])
    cantidad = forms.IntegerField(min_value=1, max_value=2147483647)
    motivo = forms.ChoiceField(choices=MovimientoInventario.MOTIVOS)
    observacion = forms.CharField(label="Observación", max_length=300, required=False)
    token = forms.CharField(widget=forms.HiddenInput)

    def __init__(self, *args, actor, practica=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.actor = actor
        self.fields["lote"].queryset = LoteInventario.objects.select_related("medicamento").filter(
            medicamento__in=inventario_visible(actor, practica)
        )
        if practica:
            self.fields["lote"].queryset = self.fields["lote"].queryset.filter(medicamento__activo=True)
        self.initial["token"] = signing.dumps({"actor": actor.pk, "operacion": str(uuid4())}, salt="movimientos037")
        for field in self.fields.values():
            field.widget.attrs["class"] = INPUT

    def clean_token(self):
        try:
            data = signing.loads(self.cleaned_data["token"], salt="movimientos037", max_age=7200)
            if data["actor"] != self.actor.pk:
                raise ValueError
            return data["operacion"]
        except (signing.BadSignature, ValueError, KeyError):
            raise forms.ValidationError("El formulario caducó. Recarga para registrar el movimiento.")


class FiltroForm(forms.Form):
    medicamento = forms.ModelChoiceField(queryset=Medicamento.objects.none(), required=False)
    lote = forms.CharField(max_length=80, required=False)
    motivo = forms.ChoiceField(
        choices=[("", "Todos los motivos"), ("edicion", "Edición de inventario")] + MovimientoInventario.MOTIVOS,
        required=False,
    )
    desde = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    hasta = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    codigo_practica = forms.CharField(label="Código de práctica", max_length=12, required=False)


class MovimientosView(AccesoInventarioMixin, View):
    def pagina(self, request, form):
        filtro = FiltroForm(request.GET, auto_id="filtro_%s")
        filtro.fields["medicamento"].queryset = inventario_visible(request.user, self.practica)
        movimientos = MovimientoInventario.objects.select_related(
            "lote__medicamento", "actor", "uso__dispensacion", "practica",
        )
        ediciones = EdicionInventario.objects.select_related("medicamento", "actor", "practica")
        if self.practica:
            movimientos = movimientos.filter(actor=request.user, practica=self.practica)
            ediciones = ediciones.filter(actor=request.user, practica=self.practica)
        if filtro.is_valid():
            valores = filtro.cleaned_data
            for campo, consulta in [("medicamento", "lote__medicamento"), ("lote", "lote__numero_lote__icontains"),
                                    ("motivo", "motivo"), ("desde", "creado_en__date__gte"), ("hasta", "creado_en__date__lte")]:
                if valores.get(campo):
                    movimientos = movimientos.filter(**{consulta: valores[campo]})
            if valores["lote"] or valores["motivo"] not in ("", "edicion"):
                ediciones = ediciones.none()
            for campo, consulta in [("medicamento", "medicamento"), ("desde", "creado_en__date__gte"),
                                    ("hasta", "creado_en__date__lte")]:
                if valores.get(campo):
                    ediciones = ediciones.filter(**{consulta: valores[campo]})
            if valores["codigo_practica"]:
                movimientos = movimientos.filter(practica__codigo__iexact=valores["codigo_practica"])
                ediciones = ediciones.filter(practica__codigo__iexact=valores["codigo_practica"])
        else:
            movimientos = movimientos.none()
            ediciones = ediciones.none()
        params = request.GET.copy()
        params.pop("page", None)
        params_ediciones = request.GET.copy()
        params_ediciones.pop("pagina_ediciones", None)
        return render(request, "pages/farmatef/movimientos.html", {
            "form": form, "filtro": filtro, "pagina": Paginator(movimientos, 30).get_page(request.GET.get("page")),
            "parametros": params.urlencode(),
            "ediciones": Paginator(ediciones, 30).get_page(request.GET.get("pagina_ediciones")),
            "parametros_ediciones": params_ediciones.urlencode(),
            "solo_ediciones": filtro.is_valid() and filtro.cleaned_data["motivo"] == "edicion",
            "practica": self.practica,
        })

    def get(self, request):
        return self.pagina(request, MovimientoForm(actor=request.user, practica=self.practica))

    def post(self, request):
        form = MovimientoForm(request.POST, actor=request.user, practica=self.practica)
        if form.is_valid():
            d = form.cleaned_data
            try:
                mover_stock(request.user, d["lote"].pk, d["sentido"], d["cantidad"], d["motivo"], d["observacion"], d["token"], practica=self.practica)
            except ValidationError as exc:
                form.add_error(None, exc)
            except IntegrityError:
                form.add_error(None, "La operación ya fue registrada. Recarga el historial antes de reintentar.")
            else:
                messages.success(request, "Movimiento registrado.")
                return redirect("farmatef:movimientos")
        return self.pagina(request, form)


class PrecioForm(forms.ModelForm):
    precio = forms.IntegerField(label="Precio unitario (CLP)", min_value=0, max_value=999999999)

    class Meta:
        model = Medicamento
        fields = ["precio"]


class EdicionMedicamentoForm(MedicamentoForm):
    precio = forms.IntegerField(label="Precio unitario (CLP)", min_value=0, max_value=999999999, required=False)
    version = forms.DateTimeField(widget=forms.HiddenInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.initial["version"] = self.instance.actualizado_en.isoformat()
        self.fields["codigo_barras"].widget.attrs.pop("aria-describedby", None)


class PrecioView(AccesoInventarioMixin, View):
    form_class = PrecioForm
    template_name = "pages/farmatef/precio.html"

    def formulario(self, request, medicamento):
        return self.form_class(request.POST if request.method == "POST" else None, instance=medicamento)

    def pagina(self, request, medicamento_id):
        inventario = inventario_visible(request.user, self.practica)
        if self.practica:
            inventario = inventario.filter(activo=True)
        medicamento = get_object_or_404(inventario, pk=medicamento_id)
        form = self.formulario(request, medicamento)
        anteriores = {campo: getattr(medicamento, campo) for campo in form.Meta.fields}
        if request.method == "POST" and form.is_valid():
            version = form.cleaned_data.get("version", medicamento.actualizado_en)
            cambios = {
                campo: {"etiqueta": str(form.fields[campo].label), "anterior": anterior, "nuevo": getattr(medicamento, campo)}
                for campo, anterior in anteriores.items() if anterior != getattr(medicamento, campo)
            }
            try:
                with transaction.atomic():
                    practica = comprobar_edicion(request.user, self.practica)
                    if version != medicamento.actualizado_en:
                        raise ValidationError("El medicamento cambió. Vuelve al inventario y abre la edición de nuevo.")
                    if cambios:
                        actualizados = inventario.filter(pk=medicamento.pk, actualizado_en=version).update(
                            **{campo: cambio["nuevo"] for campo, cambio in cambios.items()},
                            actualizado_en=timezone.now(),
                        )
                        if not actualizados:
                            raise ValidationError("El medicamento cambió. Vuelve al inventario y abre la edición de nuevo.")
                        EdicionInventario.objects.create(medicamento=medicamento, actor=request.user, cambios=cambios, practica=practica)
            except ValidationError as exc:
                form.add_error(None, exc)
            except IntegrityError:
                form.add_error(None, "No se pudo guardar la edición. Comprueba que el nombre y el código de barras sean únicos.")
            else:
                messages.success(request, "Edición registrada en Movimientos." if cambios else "No hay cambios para guardar.")
                return redirect("farmatef:inventario")
        return render(request, self.template_name, {"form": form, "medicamento": medicamento})

    get = pagina
    post = pagina


class EditarMedicamentoView(PrecioView):
    form_class = EdicionMedicamentoForm
    template_name = "pages/farmatef/editar_medicamento.html"

    def formulario(self, request, medicamento):
        return self.form_class(
            request.POST if request.method == "POST" else None, instance=medicamento, actor=medicamento.creado_por,
        )


class EstadoMedicamentoView(AccesoInventarioMixin, View):
    @transaction.atomic
    def post(self, request, medicamento_id):
        if not docente_inventario(request.user):
            raise PermissionDenied
        accion = request.POST.get("accion")
        if accion not in ("retirar", "restaurar"):
            raise PermissionDenied
        activo = accion == "restaurar"
        medicamento = get_object_or_404(inventario_visible(request.user).select_for_update(), pk=medicamento_id)
        if medicamento.activo != activo:
            anterior = medicamento.activo
            actualizado = Medicamento.objects.filter(pk=medicamento.pk, activo=anterior).update(
                activo=activo, actualizado_en=timezone.now(),
            )
            if actualizado:
                EdicionInventario.objects.create(
                    medicamento=medicamento, actor=request.user,
                    cambios={"activo": {"etiqueta": "Estado del inventario", "anterior": "Activo" if anterior else "Retirado",
                                        "nuevo": "Activo" if activo else "Retirado"}},
                )
                messages.success(request, "Medicamento restaurado." if activo else "Medicamento retirado del inventario.")
        return redirect("farmatef:inventario")
