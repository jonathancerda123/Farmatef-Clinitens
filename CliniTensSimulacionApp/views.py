from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import F, Q, Value
from django.db.models.deletion import ProtectedError
from django.db.models.functions import Concat
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.http import HttpResponse
from django.views import View
from django.views.decorators.cache import never_cache
from django.views.generic import FormView, TemplateView
from django.utils.decorators import method_decorator
from django.utils import timezone
from decimal import Decimal, ROUND_HALF_UP
from io import BytesIO
import hashlib
from uuid import uuid4
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

from CliniTensDocenteApp.models import Curso
from UsuarioApp.models import AreaDocente
from core.permissions import cargo, cursos_visibles_para_docente, es_docente, es_docente_de_area, objetos_del_docente
from .acceso_clinico import casos_visibles_para_alumno, taller_de_sesion
from .catalogo_laboratorio import catalogo_del_caso, clave_tubo, evaluar_pauta
from .laboratorio_pdf import generar_orden_laboratorio
from .enfermeria_pdf import pdf_registro_enfermeria
from .forms import (
    BuscarPacienteClinicoForm, BuscarPacienteDAUForm, BuscarPacienteEnfermeriaForm, CasoSimulacionForm,
    CierreDAUForm, ContenidoDAUDocenteForm,
    ContenidoDiagnosticoDocenteForm, ContenidoLaboratorioDocenteForm, DatosDAUForm, OrdenTubosLaboratorioForm,
    ProcedimientoDAUForm, SeleccionTubosLaboratorioForm, SolicitudLaboratorioForm,
    PacienteEnfermeriaDocenteForm, RegistroEnfermeriaForm, SeguimientoEnfermeriaForm,
)
from .models import (
    AtencionDAU, AtencionEnfermeria, CasoSimulacion, EventoKardex, IntentoSimulacion, ProcedimientoDAU,
    SolicitudLaboratorioSimulada,
)
from .preparacion import preparacion_caso, paso_url


def curso_estudiante(request, caso):
    user = request.user
    if taller_de_sesion(request) is None and cargo(user) != "RESTRICTED":
        raise PermissionDenied("Esta práctica está disponible para estudiantes inscritos.")
    if not casos_visibles_para_alumno(request).filter(pk=caso.pk).exists():
        raise Http404("La simulación no está disponible para esta cuenta.")
    return caso


class DocenteMixin(LoginRequiredMixin):
    login_url = "account_login"

    def dispatch(self, request, *args, **kwargs):
        if not es_docente(request.user):
            raise PermissionDenied("Esta sección requiere un perfil docente autorizado.")
        return super().dispatch(request, *args, **kwargs)


class EstudianteMixin(LoginRequiredMixin):
    login_url = "account_login"

    def dispatch(self, request, *args, **kwargs):
        if taller_de_sesion(request) is None and cargo(request.user) != "RESTRICTED":
            raise PermissionDenied("Esta práctica está disponible para estudiantes inscritos.")
        return super().dispatch(request, *args, **kwargs)


class DocenteModuloView(DocenteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/docente_modulo.html"
    modulo = None
    configuracion = {
        "enfermeria": {
            "titulo": "Preparar pacientes de enfermería",
            "descripcion": "Completa el paciente ficticio del caso. Comparte su identidad con DAU, laboratorio y apoyo diagnóstico; los registros de cuidados son independientes.",
            "form_class": PacienteEnfermeriaDocenteForm,
            "seccion": "Paciente simulado para enfermería",
            "clase": "enfermeria",
        },
        "dau": {
            "titulo": "Preparar Atención de urgencia (DAU)",
            "descripcion": "Configura el paciente ficticio SIM y el proceso que completará el estudiante.",
            "form_class": ContenidoDAUDocenteForm,
            "seccion": "Paciente SIM y escenario de atención",
            "clase": "dau",
        },
        "laboratorio": {
            "titulo": "Preparar laboratorio clínico",
            "descripcion": "Prepara órdenes de exámenes, tipo de muestra y tubo para generar etiquetas educativas tubo a tubo.",
            "form_class": ContenidoLaboratorioDocenteForm,
            "seccion": "Órdenes de laboratorio",
            "clase": "laboratorio",
        },
        "diagnostico": {
            "titulo": "Preparar Centro de Apoyo Diagnóstico",
            "descripcion": "Organiza resultados ficticios de laboratorio, imágenes diagnósticas, ECG e informes.",
            "form_class": ContenidoDiagnosticoDocenteForm,
            "seccion": "Resultados del Centro de Apoyo Diagnóstico",
            "clase": "diagnostico",
        },
    }

    def get_modulo(self):
        try:
            return self.configuracion[self.modulo]
        except KeyError as exc:
            raise Http404("Módulo de simulación no encontrado.") from exc

    def get_queryset(self):
        cursos = cursos_visibles_para_docente(Curso.objects.all(), self.request.user)
        queryset = CasoSimulacion.objects.filter(curso__in=cursos).select_related("curso")
        selected = self.request.GET.get("caso")
        if selected is not None:
            if not selected.isdecimal():
                raise Http404("Caso no encontrado.")
            caso = get_object_or_404(queryset, pk=selected)
            return queryset.filter(pk=caso.pk)
        return queryset

    def crear_form(self, caso, data=None):
        form_class = self.get_modulo()["form_class"]
        if self.modulo == "enfermeria":
            return form_class(data, instance=caso, prefix=f"rae-{caso.pk}")
        if self.modulo == "diagnostico":
            return form_class(data, instance=caso)
        return form_class(data, instance=caso)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        modulo = self.get_modulo()
        error_case_id = context.pop("error_case_id", None)
        error_form = context.pop("error_form", None)
        filas = []
        for caso in self.get_queryset():
            filas.append({
                "caso": caso,
                "form": error_form if caso.pk == error_case_id else self.crear_form(caso),
            })
        context.update({
            "modulo": self.modulo,
            "config": modulo,
            "filas": filas,
            "crear_caso_url": reverse("clinitens_simulacion:docente_casos") + "#nuevo-caso",
            "resultados_url": reverse("clinitens_simulacion:docente_resultados"),
        })
        if self.request.GET.get("caso") is not None:
            context["preparacion"] = preparacion_caso(filas[0]["caso"])
        return context

    def post(self, request):
        caso = get_object_or_404(self.get_queryset(), pk=request.POST.get("caso_id"))
        if caso.publicado:
            messages.error(request, "Este caso ya está publicado. Para proteger las prácticas activas, sus contenidos quedan en solo lectura.")
            return redirect(paso_url(caso, self.modulo) if "caso" in request.GET else reverse(f"clinitens_simulacion:docente_{self.modulo}"))
        form = self.crear_form(caso, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f"Se guardó el contenido de {self.get_modulo()['seccion']} para {caso.titulo}.")
            if "caso" in request.GET:
                progreso = preparacion_caso(caso)
                index = [p["modulo"] for p in progreso["pasos"]].index(self.modulo)
                return redirect(progreso["pasos"][index+1]["url"] if index < 3 else progreso["revision_url"])
            return redirect(f"clinitens_simulacion:docente_{self.modulo}")
        return self.render_to_response(self.get_context_data(
            error_case_id=caso.pk, error_form=form
        ))


class DocenteCasosView(DocenteMixin, FormView):
    template_name = "pages/clinitens/simulacion/docente.html"
    form_class = CasoSimulacionForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["actor"] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cursos = cursos_visibles_para_docente(Curso.objects.all(), self.request.user)
        context["casos"] = CasoSimulacion.objects.filter(curso__in=cursos).select_related("curso")
        context["preparaciones"] = [preparacion_caso(caso) for caso in context["casos"]]
        return context

    def form_valid(self, form):
        caso = form.save()
        messages.success(self.request, "Caso de simulación guardado como borrador.")
        return redirect(paso_url(caso, "enfermeria"))


class PrepararCasoView(DocenteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/preparar_caso.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cursos = cursos_visibles_para_docente(Curso.objects.all(), self.request.user)
        caso = get_object_or_404(CasoSimulacion.objects.select_related("curso"), pk=self.kwargs["pk"], curso__in=cursos)
        context["preparacion"] = preparacion_caso(caso)
        return context


class EliminarCasoSimulacionView(DocenteMixin, View):
    def post(self, request, pk):
        cursos = cursos_visibles_para_docente(Curso.objects.all(), request.user)
        caso = get_object_or_404(CasoSimulacion, pk=pk, curso__in=cursos)
        try:
            caso.delete()
        except ProtectedError:
            messages.error(request, "El caso tiene prácticas, atenciones o talleres asociados y debe conservarse.")
        else:
            messages.success(request, "Caso de simulación eliminado.")
        return redirect("clinitens_simulacion:docente_casos")


class PublicarCasoView(DocenteMixin, View):
    def post(self, request, pk):
        cursos = cursos_visibles_para_docente(Curso.objects.all(), request.user)
        caso = get_object_or_404(CasoSimulacion, pk=pk, curso__in=cursos)
        if not preparacion_caso(caso)["listo"]:
            messages.error(request, "Completa el proceso DAU, al menos una orden de laboratorio y un resultado del Centro de Apoyo Diagnóstico antes de publicar.")
        else:
            caso.publicado = True
            caso.save(update_fields=["publicado", "actualizado_en"])
            messages.success(request, "Caso ficticio publicado para estudiantes inscritos.")
        if request.POST.get("volver_preparacion") == "1":
            return redirect("clinitens_simulacion:preparar_caso", pk=caso.pk)
        return redirect("clinitens_simulacion:docente_casos")


class EstudianteCasosView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/estudiante.html"

    def get(self, request, *args, **kwargs):
        if kwargs.get("etapa") == "kardex":
            return redirect("clinitens_simulacion:modulo", etapa="diagnostico")
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if context.get("etapa") and context["etapa"] not in EtapaView.etapas:
            raise Http404("Módulo no encontrado.")
        casos = casos_visibles_para_alumno(self.request).select_related("curso")
        context["casos"] = casos
        context["intentos"] = {
            intento.caso_id: intento for intento in IntentoSimulacion.objects.filter(
                estudiante=self.request.user, caso__in=casos
            )
        }
        context["etapa"] = self.kwargs.get("etapa")
        context["titulo_etapa"] = EtapaView.etapas.get(context["etapa"], "Práctica clínica simulada")
        if context["etapa"] in (None, "laboratorio", "diagnostico"):
            context.setdefault("form_busqueda", BuscarPacienteClinicoForm(destino=context["etapa"]))
        return context

    def post(self, request, *args, **kwargs):
        destino = kwargs.get("etapa")
        if destino not in (None, "laboratorio", "diagnostico"):
            raise Http404("Módulo no encontrado.")
        form = BuscarPacienteClinicoForm(request.POST, destino=destino)
        if form.is_valid():
            caso = pacientes_sim_del_alumno(request).filter(
                paciente_codigo__iexact=form.cleaned_data["codigo"],
            ).first()
            if caso:
                if form.cleaned_data["destino"] == "diagnostico":
                    return redirect("clinitens_simulacion:etapa", pk=caso.pk, etapa="diagnostico")
                clave = f"laboratorio_draft_{caso.pk}"
                request.session[clave] = {**request.session.get(clave, {}), "paciente": caso.paciente_codigo}
                url = reverse("clinitens_simulacion:solicitud_laboratorio", kwargs={"pk": caso.pk})
                return redirect(f"{url}?paso=examenes")
            form.add_error("codigo", "No encontramos ese código SIM entre los casos publicados de tus cursos.")
        return self.render_to_response(self.get_context_data(form_busqueda=form), status=400)


class EtapaView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/etapa.html"
    etapas = {"dau": "Atención de urgencia (DAU)", "laboratorio": "Laboratorio clínico", "diagnostico": "Centro de Apoyo Diagnóstico"}

    def obtener_caso(self):
        caso = get_object_or_404(CasoSimulacion.objects.select_related("curso"), pk=self.kwargs["pk"])
        return curso_estudiante(self.request, caso)

    def get(self, request, *args, **kwargs):
        if kwargs.get("etapa") == "dau":
            return redirect("clinitens_simulacion:dau_inicio")
        if kwargs.get("etapa") == "kardex":
            return redirect("clinitens_simulacion:etapa", pk=kwargs["pk"], etapa="diagnostico")
        if kwargs.get("etapa") == "laboratorio":
            return redirect("clinitens_simulacion:solicitud_laboratorio", pk=kwargs["pk"])
        return super().get(request, *args, **kwargs)

    def intento(self, caso):
        intento, _ = IntentoSimulacion.objects.get_or_create(caso=caso, estudiante=self.request.user)
        return intento

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        caso = self.obtener_caso()
        etapa = self.kwargs["etapa"]
        if etapa not in self.etapas:
            raise Http404("Etapa no encontrada.")
        intento = self.intento(caso)
        context.update({"caso": caso, "etapa": etapa, "titulo_etapa": self.etapas[etapa], "intento": intento})
        if etapa == "dau":
            context["form"] = DatosDAUForm(initial=intento.datos_dau)
        elif etapa == "laboratorio":
            context["tubos_recolectados"] = intento.tubos_laboratorio or {}
            context["tubos"] = [
                {**tubo, "recolectado": bool(context["tubos_recolectados"].get(tubo["id"], {}).get("recolectado"))}
                for tubo in grupos_tubos(caso)
            ]
            context["etiquetas_url"] = reverse("clinitens_simulacion:etiquetas_laboratorio", kwargs={"pk": caso.pk})
        else:
            revisados = set(intento.documentos_diagnosticos_revisados or [])
            grupos_documentos = [
                (tipo, etiqueta, [
                    {**documento, "revisado": documento.get("id") in revisados}
                    for documento in (caso.documentos_diagnosticos or [])
                    if documento.get("tipo") == tipo
                ])
                for tipo, etiqueta in (
                    ("laboratorio", "Resultados de laboratorio"),
                    ("imagen", "Imágenes diagnósticas"),
                    ("ecg", "Electrocardiogramas (ECG)"),
                    ("informe", "Informes del paciente"),
                )
            ]
            context["documentos_por_tipo"] = [grupo for grupo in grupos_documentos if grupo[2]]
        return context

    def post(self, request, pk, etapa):
        if etapa == "dau":
            return redirect("clinitens_simulacion:dau_inicio")
        caso = self.obtener_caso()
        if etapa not in self.etapas:
            raise Http404("Etapa no encontrada.")
        intento = self.intento(caso)
        if etapa == "dau":
            form = DatosDAUForm(request.POST)
            if form.is_valid():
                intento.datos_dau = form.cleaned_data
                intento.save(update_fields=["datos_dau", "actualizado_en"])
                messages.success(request, "Registro DAU educativo guardado.")
                return redirect("clinitens_simulacion:etapa", pk=pk, etapa=etapa)
        elif etapa == "laboratorio":
            tubos = {item["id"]: item for item in grupos_tubos(caso)}
            tubo_id = request.POST.get("tubo_id", "")
            if not tubo_id or tubo_id not in tubos:
                raise Http404("Tubo de laboratorio no encontrado.")
            avance = dict(intento.tubos_laboratorio or {})
            avance[tubo_id] = {"recolectado": True, "registrado_en": timezone.now().isoformat()}
            intento.tubos_laboratorio = avance
            intento.save(update_fields=["tubos_laboratorio", "actualizado_en"])
            messages.success(request, "Tubo registrado en la simulación. Ya puedes imprimir su etiqueta educativa.")
            return redirect("clinitens_simulacion:etapa", pk=pk, etapa=etapa)
        elif etapa == "diagnostico":
            documento_id = request.POST.get("documento_id", "")
            ids = {item.get("id") for item in (caso.documentos_diagnosticos or [])}
            if not documento_id or documento_id not in ids:
                raise Http404("Resultado diagnóstico no encontrado.")
            revisados = set(intento.documentos_diagnosticos_revisados or [])
            revisados.add(documento_id)
            intento.documentos_diagnosticos_revisados = sorted(revisados)
            intento.save(update_fields=["documentos_diagnosticos_revisados", "actualizado_en"])
            messages.success(request, "Revisión registrada en tu práctica educativa.")
            return redirect("clinitens_simulacion:etapa", pk=pk, etapa=etapa)
        context = self.get_context_data()
        context["form"] = form
        return self.render_to_response(context)


def grupos_tubos(caso):
    grupos = {}
    for orden in (caso.ordenes_laboratorio or []):
        tubo = str(orden.get("tubo", "")).strip()
        muestra = str(orden.get("muestra", "")).strip()
        examen = str(orden.get("examen", "")).strip()
        if not tubo or not muestra or not examen:
            continue
        clave = f"{muestra.casefold()}|{tubo.casefold()}"
        if clave not in grupos:
            identificador = hashlib.sha256(clave.encode("utf-8")).hexdigest()[:20]
            grupos[clave] = {"id": identificador, "tubo": tubo, "muestra": muestra, "examenes": []}
        grupos[clave]["examenes"].append(examen)
    return list(grupos.values())


class EtiquetasLaboratorioView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/etiquetas_laboratorio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        caso = get_object_or_404(CasoSimulacion.objects.select_related("curso"), pk=self.kwargs["pk"])
        curso_estudiante(self.request, caso)
        intento = get_object_or_404(IntentoSimulacion, caso=caso, estudiante=self.request.user)
        recolectados = intento.tubos_laboratorio or {}
        context.update({
            "caso": caso,
            "tubos": [tubo for tubo in grupos_tubos(caso) if recolectados.get(tubo["id"], {}).get("recolectado")],
        })
        return context


class LaboratorioSolicitudView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/laboratorio.html"

    def obtener_caso(self):
        caso = get_object_or_404(CasoSimulacion.objects.select_related("curso"), pk=self.kwargs["pk"])
        return curso_estudiante(self.request, caso)

    def get_context_data(self, *, paso=None, formulario=None, **kwargs):
        context = super().get_context_data(**kwargs)
        caso = self.obtener_caso()
        orden = None
        codigo_orden = self.request.GET.get("orden")
        if codigo_orden:
            if not codigo_orden.isascii() or not codigo_orden.isdecimal() or len(codigo_orden) > 18:
                raise Http404("Orden no encontrada.")
            orden = get_object_or_404(
                SolicitudLaboratorioSimulada, pk=codigo_orden, caso=caso, estudiante=self.request.user,
            )
        catalogo = catalogo_del_caso(caso)
        borrador = self.request.session.get(f"laboratorio_draft_{caso.pk}", {})
        examenes = [catalogo[clave] for clave in borrador.get("examenes", []) if clave in catalogo]
        paso = paso or self.request.GET.get("paso", "paciente")
        if paso not in {"paciente", "examenes", "tubos", "resumen"} or borrador.get("paciente") != caso.paciente_codigo:
            paso = "paciente"
        elif paso in {"tubos", "resumen"} and not examenes:
            paso = "examenes"
        elif paso == "resumen" and not borrador.get("codigo_orden"):
            paso = "tubos"
        elif paso == "resumen" and not SeleccionTubosLaboratorioForm(
            borrador.get("tubos", {}), examenes=examenes, catalogo=catalogo.values(),
        ).is_valid():
            paso = "tubos"
        tubos = grupos_tubos_snapshot(examenes) if paso == "resumen" else []
        if formulario is None:
            if paso == "paciente":
                formulario = BuscarPacienteEnfermeriaForm()
            elif paso == "examenes":
                formulario = SolicitudLaboratorioForm(catalogo=catalogo.values(), initial={
                    "examenes": borrador.get("examenes", []), "prioridad": borrador.get("prioridad", "RUTINA"),
                    "observaciones": borrador.get("observaciones", ""),
                })
            elif paso == "tubos":
                formulario = SeleccionTubosLaboratorioForm(
                    examenes=examenes, catalogo=catalogo.values(), initial=borrador.get("tubos", {}),
                )
            elif paso == "resumen":
                formulario = OrdenTubosLaboratorioForm(tubos=tubos)
        context.update({
            "caso": caso, "orden": orden, "paso": paso, "draft": borrador, "form": formulario,
            "funcionario": self.request.user.get_full_name().strip() or self.request.user.get_username(),
            "examenes": examenes,
            "tubos": tubos,
            "opciones_examen": [
                {"control": checkbox, "examen": catalogo[str(checkbox.data["value"])]}
                for checkbox in formulario["examenes"]
                if str(checkbox.data["value"]) in catalogo
            ] if paso == "examenes" else [],
            "historial": SolicitudLaboratorioSimulada.objects.filter(caso=caso, estudiante=self.request.user)[:20],
        })
        return context

    def post(self, request, pk):
        caso = self.obtener_caso()
        url = reverse("clinitens_simulacion:solicitud_laboratorio", kwargs={"pk": pk})
        paso = request.POST.get("paso", "paciente")
        clave = f"laboratorio_draft_{caso.pk}"
        borrador = request.session.get(clave, {})
        if paso == "paciente":
            form = BuscarPacienteEnfermeriaForm(request.POST)
            if form.is_valid():
                if form.cleaned_data["codigo"].casefold() == caso.paciente_codigo.casefold():
                    request.session[clave] = {**borrador, "paciente": caso.paciente_codigo}
                    return redirect(f"{url}?paso=examenes")
                form.add_error("codigo", "El código SIM no corresponde al paciente de este caso.")
            return self.render_to_response(self.get_context_data(paso="paciente", formulario=form), status=400)
        if borrador.get("paciente") != caso.paciente_codigo:
            return redirect(url)
        catalogo = catalogo_del_caso(caso)
        if paso == "examenes":
            form = SolicitudLaboratorioForm(request.POST, catalogo=catalogo.values())
            if not form.is_valid():
                return self.render_to_response(self.get_context_data(paso="examenes", formulario=form), status=400)
            request.session[clave] = {"paciente": caso.paciente_codigo, **form.cleaned_data}
            return redirect(f"{url}?paso=tubos")
        ids = borrador.get("examenes", [])
        if not ids or not set(ids).issubset(catalogo):
            messages.error(request, "La selección expiró o cambió. Vuelve a elegir los exámenes.")
            return redirect(f"{url}?paso=examenes")
        examenes = [catalogo[identificador] for identificador in ids]
        if paso == "tubos":
            form = SeleccionTubosLaboratorioForm(request.POST, examenes=examenes, catalogo=catalogo.values())
            if not form.is_valid():
                return self.render_to_response(self.get_context_data(paso="tubos", formulario=form), status=400)
            request.session[clave] = {
                **borrador, "tubos": form.cleaned_data,
                "codigo_orden": borrador.get("codigo_orden") or f"LAB-SIM-{uuid4().hex[:20].upper()}",
            }
            return redirect(f"{url}?paso=resumen")
        if paso == "emitir":
            form = SeleccionTubosLaboratorioForm(
                borrador.get("tubos", {}), examenes=examenes, catalogo=catalogo.values(),
            )
            if not borrador.get("codigo_orden") or not form.is_valid():
                return redirect(f"{url}?paso=tubos")
            tubos = grupos_tubos_snapshot(examenes)
            orden_tubos = OrdenTubosLaboratorioForm(request.POST, tubos=tubos)
            if not orden_tubos.is_valid():
                return self.render_to_response(self.get_context_data(paso="resumen", formulario=orden_tubos), status=400)
            if len(tubos) > 1:
                posiciones = {
                    clave_tubo(tubo["muestra"], tubo["tubo"]): orden_tubos.cleaned_data[tubo["id"]]
                    for tubo in tubos
                }
                examenes.sort(key=lambda examen: posiciones[clave_tubo(examen["muestra"], examen["tubo"])])
            orden, _ = SolicitudLaboratorioSimulada.objects.get_or_create(
                codigo=borrador["codigo_orden"], caso=caso, estudiante=request.user, defaults={
                    "examenes": examenes, "prioridad": borrador["prioridad"], "observaciones": borrador["observaciones"],
                    "retroalimentacion": evaluar_pauta(caso.pauta_laboratorio, examenes, catalogo),
                },
            )
            request.session.pop(clave, None)
            messages.success(request, "Orden educativa emitida correctamente.")
            return redirect(f"{url}?orden={orden.pk}")
        raise Http404("Paso de laboratorio no encontrado.")


class HistorialLaboratorioView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/historial_laboratorio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        casos = casos_visibles_para_alumno(self.request)
        context["ordenes"] = SolicitudLaboratorioSimulada.objects.filter(estudiante=self.request.user, caso__in=casos).select_related("caso")[:100]
        return context


def grupos_tubos_snapshot(examenes):
    class Snapshot:
        ordenes_laboratorio = examenes
    return grupos_tubos(Snapshot())


class OrdenLaboratorioPDFView(EstudianteMixin, View):
    def get(self, request, pk):
        orden = get_object_or_404(SolicitudLaboratorioSimulada.objects.select_related("caso"), pk=pk, estudiante=request.user, caso__in=casos_visibles_para_alumno(request))
        operador = request.user.get_full_name().strip() or request.user.get_username()
        response = HttpResponse(generar_orden_laboratorio(orden, operador), content_type="application/pdf")
        disposition = "attachment" if request.GET.get("descargar") == "1" else "inline"
        response["Content-Disposition"] = f'{disposition}; filename="{orden.codigo}.pdf"'
        return response


class EtiquetasOrdenLaboratorioView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/etiquetas_orden_laboratorio.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        orden = get_object_or_404(SolicitudLaboratorioSimulada.objects.select_related("caso"), pk=self.kwargs["pk"], estudiante=self.request.user, caso__in=casos_visibles_para_alumno(self.request))
        context.update({"orden": orden, "caso": orden.caso, "tubos": grupos_tubos_snapshot(orden.examenes)})
        return context


class DocenteResultadosView(DocenteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/resultados.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cursos = cursos_visibles_para_docente(Curso.objects.all(), self.request.user)
        casos = CasoSimulacion.objects.filter(curso__in=cursos).select_related("curso")
        context["casos"] = casos
        intentos = list(IntentoSimulacion.objects.filter(caso__in=casos).select_related("caso", "estudiante").prefetch_related("eventos_kardex"))
        for intento in intentos:
            tubos = intento.tubos_laboratorio or {}
            intento.tubos_resumen = [
                f"{tubo['tubo']} · {tubo['muestra']}"
                for tubo in grupos_tubos(intento.caso)
                if tubos.get(tubo["id"], {}).get("recolectado")
            ]
            revisados = set(intento.documentos_diagnosticos_revisados or [])
            intento.documentos_revisados_resumen = [
                doc.get("titulo") for doc in (intento.caso.documentos_diagnosticos or [])
                if doc.get("id") in revisados
            ]
        context["intentos"] = intentos
        return context


def pacientes_sim_del_alumno(request):
    return casos_visibles_para_alumno(request).exclude(paciente_codigo="").select_related("curso")


def atenciones_enfermeria_del_alumno(request):
    return AtencionEnfermeria.objects.filter(
        estudiante=request.user, caso__in=casos_visibles_para_alumno(request),
    ).select_related("caso", "caso__curso")


def atenciones_enfermeria_del_docente(cursos):
    return AtencionEnfermeria.objects.filter(caso__curso__in=cursos).select_related(
        "caso", "caso__curso", "estudiante",
    )


class EnfermeriaInicioView(EstudianteMixin, FormView):
    template_name = "pages/clinitens/simulacion/enfermeria_inicio.html"
    form_class = BuscarPacienteEnfermeriaForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["casos"] = pacientes_sim_del_alumno(self.request)
        context["funcionario"] = self.request.user.get_full_name().strip() or self.request.user.get_username()
        return context

    def form_valid(self, form):
        caso = pacientes_sim_del_alumno(self.request).filter(
            paciente_codigo__iexact=form.cleaned_data["codigo"],
        ).first()
        if not caso:
            form.add_error("codigo", "No encontramos ese código SIM entre los casos publicados de tus cursos.")
            return self.form_invalid(form)
        atencion, _ = AtencionEnfermeria.objects.get_or_create(
            caso=caso, estudiante=self.request.user, finalizada=False,
        )
        return redirect("clinitens_simulacion:enfermeria_registro", pk=atencion.pk)


class EnfermeriaHistorialView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/enfermeria_historial.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_obj"] = Paginator(
            atenciones_enfermeria_del_alumno(self.request), 20,
        ).get_page(self.request.GET.get("page"))
        return context


class EliminarBorradorEnfermeriaView(EstudianteMixin, View):
    @transaction.atomic
    def post(self, request, pk):
        atencion = get_object_or_404(atenciones_enfermeria_del_alumno(request).select_for_update(), pk=pk)
        if atencion.finalizada:
            messages.error(request, "La atención finalizada se conserva en el historial.")
        else:
            eliminadas, _ = AtencionEnfermeria.objects.filter(pk=pk, finalizada=False, version=atencion.version).delete()
            if eliminadas:
                messages.success(request, "Borrador de enfermería eliminado.")
        return redirect("clinitens_simulacion:enfermeria_historial")


class EnfermeriaRegistroView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/enfermeria_registro.html"

    def get_atencion(self):
        return get_object_or_404(
            atenciones_enfermeria_del_alumno(self.request), pk=self.kwargs["pk"],
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        atencion = context.get("atencion") or self.get_atencion()
        context.update({
            "atencion": atencion, "caso": atencion.caso,
            "funcionario": self.request.user.get_full_name().strip() or self.request.user.get_username(),
        })
        context.setdefault("form", RegistroEnfermeriaForm(initial={
            "version": atencion.version, "cuidados": atencion.cuidados,
            "observaciones": atencion.observaciones,
        }))
        return context

    def post(self, request, pk):
        atencion = self.get_atencion()
        form = RegistroEnfermeriaForm(request.POST)
        if atencion.finalizada:
            form.add_error(None, "Esta atención ya está finalizada y se conserva en modo lectura. Tus cambios no se guardaron.")
            return self.render_to_response(self.get_context_data(atencion=atencion, form=form, conflicto=True), status=409)
        if not form.is_valid():
            return self.render_to_response(self.get_context_data(atencion=atencion, form=form), status=400)
        data = form.cleaned_data
        finalizada = data["accion"] == "finalizar"
        now = timezone.now()
        updated = atenciones_enfermeria_del_alumno(request).filter(
            pk=pk, finalizada=False, version=data["version"],
        ).update(
            cuidados=data["cuidados"], observaciones=data["observaciones"],
            finalizada=finalizada, finalizada_en=now if finalizada else None,
            actualizada_en=now, version=F("version") + 1,
        )
        if not updated:
            form.add_error(None, "El registro cambió en otra pestaña o se finalizó. Tus cambios no se guardaron; copia tu texto y recarga el registro para revisar la versión vigente.")
            return self.render_to_response(self.get_context_data(atencion=atencion, form=form, conflicto=True), status=409)
        messages.success(request, "Atención de enfermería finalizada." if finalizada else "Borrador de enfermería guardado.")
        return redirect("clinitens_simulacion:enfermeria_registro", pk=pk)


class DocenteEnfermeriaMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return es_docente_de_area(self.request.user, AreaDocente.ENFERMERIA)

    def cursos(self):
        return objetos_del_docente(Curso.objects.all(), self.request.user)

    def atenciones(self):
        return atenciones_enfermeria_del_docente(self.cursos())


class DocenteEnfermeriaSeguimientoView(DocenteEnfermeriaMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/enfermeria_seguimiento.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        filtros = SeguimientoEnfermeriaForm(self.request.GET or None, cursos=self.cursos())
        atenciones = self.atenciones()
        if filtros.is_valid():
            curso = filtros.cleaned_data["curso"]
            estudiante = filtros.cleaned_data["estudiante"]
            estado = filtros.cleaned_data["estado"]
            if curso:
                atenciones = atenciones.filter(caso__curso=curso)
            if estudiante:
                atenciones = atenciones.alias(
                    nombre_estudiante=Concat("estudiante__first_name", Value(" "), "estudiante__last_name"),
                ).filter(Q(nombre_estudiante__icontains=estudiante) | Q(estudiante__username__icontains=estudiante))
            if estado:
                atenciones = atenciones.filter(finalizada=estado == "finalizada")
        elif filtros.is_bound:
            atenciones = atenciones.none()
        context.update({
            "filtros": filtros,
            "page_obj": Paginator(atenciones, 20).get_page(self.request.GET.get("page")),
        })
        return context


class DocenteEnfermeriaDetalleView(DocenteEnfermeriaMixin, TemplateView):
    template_name = EnfermeriaRegistroView.template_name

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        atencion = get_object_or_404(self.atenciones(), pk=self.kwargs["pk"])
        context.update({
            "atencion": atencion, "caso": atencion.caso, "modo_docente": True,
            "funcionario": atencion.estudiante.get_full_name().strip() or atencion.estudiante.get_username(),
        })
        return context


@method_decorator(never_cache, name="dispatch")
class EnfermeriaImpresionView(LoginRequiredMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/enfermeria_impresion.html"
    descargar_pdf = False

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        actor = self.request.user
        if es_docente_de_area(actor, AreaDocente.ENFERMERIA):
            atenciones = atenciones_enfermeria_del_docente(objetos_del_docente(Curso.objects.all(), actor))
            detalle = "clinitens_simulacion:docente_enfermeria_detalle"
        elif cargo(actor) == "RESTRICTED" or taller_de_sesion(self.request) is not None:
            atenciones = atenciones_enfermeria_del_alumno(self.request).select_related("estudiante")
            detalle = "clinitens_simulacion:enfermeria_registro"
        else:
            raise PermissionDenied
        context["atencion"] = get_object_or_404(atenciones, pk=self.kwargs["pk"])
        context["volver_url"] = reverse(detalle, args=[context["atencion"].pk])
        return context

    def render_to_response(self, context, **response_kwargs):
        if not self.descargar_pdf:
            return super().render_to_response(context, **response_kwargs)
        atencion = context["atencion"]
        response = HttpResponse(pdf_registro_enfermeria(atencion), content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="registro-enfermeria-{atencion.pk}.pdf"'
        return response


def atenciones_dau_del_alumno(request):
    return AtencionDAU.objects.filter(
        estudiante=request.user, caso__in=casos_visibles_para_alumno(request),
    ).select_related("caso", "caso__curso")


class DAUInicioView(EstudianteMixin, FormView):
    template_name = "pages/clinitens/simulacion/dau_inicio.html"
    form_class = BuscarPacienteDAUForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["casos"] = pacientes_sim_del_alumno(self.request)
        context["historial_url"] = reverse("clinitens_simulacion:dau_historial")
        return context

    def form_valid(self, form):
        caso = pacientes_sim_del_alumno(self.request).filter(
            paciente_codigo__iexact=form.cleaned_data["codigo"]
        ).first()
        if not caso:
            form.add_error("codigo", "No encontramos ese código SIM entre los casos publicados de tus cursos.")
            return self.form_invalid(form)
        atencion = AtencionDAU.objects.filter(
            caso=caso, estudiante=self.request.user, finalizada=False
        ).order_by("-actualizada_en", "-pk").first()
        if not atencion:
            atencion = AtencionDAU.objects.create(caso=caso, estudiante=self.request.user)
        return redirect("clinitens_simulacion:dau_registro", pk=atencion.pk)


class DAUHistorialView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/dau_historial.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["atenciones"] = atenciones_dau_del_alumno(self.request)
        return context


class EliminarBorradorDAUView(EstudianteMixin, View):
    @transaction.atomic
    def post(self, request, pk):
        atencion = get_object_or_404(atenciones_dau_del_alumno(request).select_for_update(), pk=pk)
        if atencion.finalizada or atencion.procedimientos.exists():
            messages.error(request, "La atención está finalizada o tiene procedimientos registrados.")
        else:
            try:
                AtencionDAU.objects.filter(pk=pk, finalizada=False).delete()
            except ProtectedError:
                messages.error(request, "La atención tiene registros asociados y debe conservarse.")
            else:
                messages.success(request, "Borrador de urgencia eliminado.")
        return redirect("clinitens_simulacion:dau_historial")


class DAURegistroView(EstudianteMixin, TemplateView):
    template_name = "pages/clinitens/simulacion/dau_registro.html"

    def get_atencion(self):
        return get_object_or_404(
            atenciones_dau_del_alumno(self.request), pk=self.kwargs["pk"]
        )

    @staticmethod
    def calcular(signos):
        pas = signos.get("pa_sistolica")
        pad = signos.get("pa_diastolica")
        peso = signos.get("peso")
        talla = signos.get("talla")
        pam = ((Decimal(pas) + Decimal("2") * Decimal(pad)) / Decimal("3")).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        ) if pas not in (None, "") and pad not in (None, "") else None
        imc = (Decimal(peso) / ((Decimal(talla) / Decimal("100")) ** 2)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        ) if peso not in (None, "") and talla not in (None, "") else None
        return pam, imc

    def get_context_data(self, *, signos_form=None, procedimiento_form=None, cierre_form=None, **kwargs):
        context = super().get_context_data(**kwargs)
        atencion = self.get_atencion()
        signos_form = signos_form or DatosDAUForm(initial=atencion.signos_vitales)
        cierre_form = cierre_form or CierreDAUForm(initial=atencion.cierre)
        procedimiento_form = procedimiento_form or ProcedimientoDAUForm()
        for form in (signos_form, cierre_form, procedimiento_form):
            for field in form.fields.values():
                field.widget.attrs.setdefault("class", "input")
                if atencion.finalizada:
                    field.disabled = True
        context.update({
            "atencion": atencion,
            "caso": atencion.caso,
            "signos_form": signos_form,
            "cierre_form": cierre_form,
            "procedimiento_form": procedimiento_form,
            "procedimientos": atencion.procedimientos.select_related("registrado_por"),
            "funcionario": self.request.user.get_full_name().strip() or self.request.user.get_username(),
        })
        context["pam"], context["imc"] = self.calcular(atencion.signos_vitales)
        return context

    def post(self, request, pk):
        atencion = self.get_atencion()
        if atencion.finalizada:
            messages.error(request, "Este DAU está cerrado y se conserva en modo lectura.")
            return redirect("clinitens_simulacion:dau_registro", pk=pk)
        action = request.POST.get("action")
        editable = atenciones_dau_del_alumno(request).filter(pk=pk, finalizada=False)
        if action == "guardar_signos":
            form = DatosDAUForm(request.POST)
            if form.is_valid():
                signos = {
                    key: str(value) if value is not None else ""
                    for key, value in form.cleaned_data.items()
                }
                pam, imc = self.calcular(signos)
                signos["pam"] = str(pam) if pam is not None else ""
                signos["imc"] = str(imc) if imc is not None else ""
                if not editable.update(signos_vitales=signos, actualizada_en=timezone.now()):
                    messages.error(request, "El DAU se cerró antes de guardar los signos vitales.")
                    return redirect("clinitens_simulacion:dau_registro", pk=pk)
                messages.success(request, "Signos del escenario guardados.")
                return redirect("clinitens_simulacion:dau_registro", pk=pk)
            return self.render_to_response(self.get_context_data(signos_form=form))

        if action == "agregar_procedimiento":
            form = ProcedimientoDAUForm(request.POST)
            if form.is_valid():
                with transaction.atomic():
                    if not editable.update(actualizada_en=timezone.now()):
                        messages.error(request, "El DAU se cerró antes de agregar el procedimiento.")
                        return redirect("clinitens_simulacion:dau_registro", pk=pk)
                    ProcedimientoDAU.objects.create(
                        atencion=atencion,
                        registrado_por=request.user,
                        **form.cleaned_data,
                    )
                messages.success(request, "Procedimiento agregado al historial educativo.")
                return redirect("clinitens_simulacion:dau_registro", pk=pk)
            return self.render_to_response(self.get_context_data(procedimiento_form=form))

        if action in {"guardar_cierre", "finalizar"}:
            form = CierreDAUForm(request.POST)
            if form.is_valid():
                finaliza = action == "finalizar"
                if finaliza and not (
                    any(form.cleaned_data.values())
                    or any(valor not in ("", None) for valor in atencion.signos_vitales.values())
                    or atencion.procedimientos.exists()
                ):
                    form.add_error(None, "Registra algún dato de cierre, un procedimiento o signos vitales antes de finalizar.")
                    return self.render_to_response(self.get_context_data(cierre_form=form))
                ahora = timezone.now()
                if not editable.update(
                    cierre=form.cleaned_data, finalizada=finaliza, finalizada_en=ahora if finaliza else None, actualizada_en=ahora,
                ):
                    messages.error(request, "El DAU se cerró antes de guardar estos cambios.")
                    return redirect("clinitens_simulacion:dau_registro", pk=pk)
                if finaliza:
                    messages.success(request, "DAU simulado finalizado y disponible en tu historial.")
                else:
                    messages.success(request, "Borrador de cierre guardado.")
                return redirect("clinitens_simulacion:dau_registro", pk=pk)
            return self.render_to_response(self.get_context_data(cierre_form=form))

        raise Http404("Acción no encontrada.")


def descargar_dau_pdf(request, pk):
    if not request.user.is_authenticated:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    if taller_de_sesion(request) is None and cargo(request.user) != "RESTRICTED":
        raise PermissionDenied("Este documento corresponde a la práctica del estudiante.")
    atencion = get_object_or_404(
        atenciones_dau_del_alumno(request).filter(finalizada=True), pk=pk
    )
    buffer = BytesIO()
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="DAUTitle", parent=styles["Title"], alignment=TA_CENTER, textColor=colors.HexColor("#2367b1"), fontSize=17, leading=21))
    styles.add(ParagraphStyle(name="DAUSection", parent=styles["Heading2"], textColor=colors.HexColor("#2367b1"), fontSize=11, leading=14, spaceBefore=8, spaceAfter=5))
    styles.add(ParagraphStyle(name="DAUSmall", parent=styles["Normal"], fontSize=8, textColor=colors.HexColor("#566b71")))
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm, topMargin=22 * mm, bottomMargin=18 * mm)
    story = [
        Paragraph("DOCUMENTO DE ATENCIÓN DE URGENCIA (DAU)", styles["DAUTitle"]),
        Paragraph("SIMULACIÓN EDUCATIVA — DATOS FICTICIOS", styles["DAUSmall"]),
        Spacer(1, 8 * mm),
        Paragraph("Identificación del paciente", styles["DAUSection"]),
    ]
    case = atencion.caso
    patient_rows = [
        ["Nombre", case.paciente_nombre, "Código SIM", case.paciente_codigo],
        ["Sexo", case.get_paciente_sexo_display(), "Edad", f"{case.paciente_edad} años"],
        ["Nacimiento", case.paciente_fecha_nacimiento.strftime("%d-%m-%Y") if case.paciente_fecha_nacimiento else "—", "Comuna", case.paciente_comuna or "—"],
        ["Antecedentes ficticios", case.paciente_antecedentes or "—", "Funcionario", request.user.get_full_name().strip() or request.user.get_username()],
    ]
    patient_table = Table(patient_rows, colWidths=[27 * mm, 54 * mm, 27 * mm, 54 * mm])
    patient_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#d6e0e6")),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#edf4fa")),
        ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#edf4fa")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.extend([patient_table, Paragraph("Signos vitales", styles["DAUSection"])])
    signs = atencion.signos_vitales
    labels = [
        ("PA Sistólica", "pa_sistolica", "mmHg"), ("PA Diastólica", "pa_diastolica", "mmHg"),
        ("PAM (cálculo)", "pam", "mmHg"), ("FC", "frecuencia_cardiaca", "lpm"),
        ("FR", "frecuencia_respiratoria", "rpm"), ("Temperatura", "temperatura", "°C"),
        ("Saturación O₂", "saturacion_oxigeno", "%"), ("HGT", "hgt", "mg/dL"),
        ("Peso", "peso", "kg"), ("Talla", "talla", "cm"), ("IMC (cálculo)", "imc", "kg/m²"),
    ]
    rows = [["Dato", "Registro", "Dato", "Registro"]]
    pairs = list(zip(labels[::2], labels[1::2] + [("", "", "")]))
    for left, right in pairs:
        left_val = f"{signs.get(left[1], '—')} {left[2]}" if left[1] else "—"
        right_val = f"{signs.get(right[1], '—')} {right[2]}" if right[1] else "—"
        rows.append([left[0], left_val, right[0] or "—", right_val])
    vitals_table = Table(rows, colWidths=[42 * mm, 42 * mm, 42 * mm, 42 * mm])
    vitals_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e5eff8")),
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#d6e0e6")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.extend([vitals_table, Paragraph("Registro de procedimientos", styles["DAUSection"])])
    procedures = atencion.procedimientos.all()
    procedure_rows = [["Fecha y hora", "Procedimiento", "Observaciones", "Rol simulado"]]
    procedure_rows.extend([
        [p.registrado_en.strftime("%d-%m-%Y %H:%M"), p.procedimiento, p.observaciones or "—", p.get_responsable_display()]
        for p in procedures
    ] or [["—", "Sin procedimientos registrados", "—", "—"]])
    proc_table = Table(procedure_rows, colWidths=[32 * mm, 50 * mm, 47 * mm, 39 * mm], repeatRows=1)
    proc_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e5eff8")),
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#d6e0e6")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.extend([proc_table])
    closure_labels = [
        ("Motivo de consulta", "motivo_consulta"), ("Antecedentes relevantes", "antecedentes_relevantes"),
        ("Evaluación realizada", "evaluacion_realizada"), ("Observaciones", "observaciones"),
        ("Indicaciones educativas de cierre", "indicaciones_alta"),
    ]
    for label, key in closure_labels:
        value = atencion.cierre.get(key) or "—"
        story.extend([Paragraph(label, styles["DAUSection"]), Paragraph(escape(str(value)).replace("\n", "<br/>"), styles["BodyText"])])
    story.append(Spacer(1, 8 * mm))
    story.append(Paragraph(
        f"SIMULACIÓN EDUCATIVA — Datos ficticios. Funcionario: {escape(request.user.get_full_name().strip() or request.user.get_username())}. Fecha de cierre: {timezone.localtime(atencion.finalizada_en).strftime('%d-%m-%Y %H:%M')}.",
        styles["DAUSmall"],
    ))

    def footer(canvas, document):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#d6e0e6"))
        canvas.line(18 * mm, 14 * mm, A4[0] - 18 * mm, 14 * mm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#566b71"))
        canvas.drawString(18 * mm, 9 * mm, "DAU simulado · no válido para atención clínica")
        canvas.drawRightString(A4[0] - 18 * mm, 9 * mm, f"Página {document.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    response = HttpResponse(buffer.getvalue(), content_type="application/pdf")
    disposition = "inline" if request.GET.get("inline") == "1" else "attachment"
    response["Content-Disposition"] = f'{disposition}; filename="DAU-{case.paciente_codigo}.pdf"'
    return response
