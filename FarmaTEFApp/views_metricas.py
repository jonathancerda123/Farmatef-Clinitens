from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.shortcuts import render
from django.views import View

from core.mixins import PermitsPositionMixin
from core.permissions import es_docente_de_area
from UsuarioApp.models import AreaDocente
from .inventario import inventario_visible


class MetricasView(PermitsPositionMixin, View):
    def get(self, request):
        if not es_docente_de_area(request.user, AreaDocente.FARMACIA):
            raise PermissionDenied
        relation = "lotes__movimientos"
        salida = Q(lotes__movimientos__sentido="salida")
        medicamentos = inventario_visible(request.user).annotate(
            ventas=Sum(relation + "__cantidad", filter=salida & Q(lotes__movimientos__motivo="venta"), default=0),
            dispensadas=Sum(relation + "__cantidad", filter=salida & Q(lotes__movimientos__motivo="dispensacion"), default=0),
            salidas=Sum(relation + "__cantidad", filter=salida, default=0),
        )
        resumen = medicamentos.aggregate(
            total_ventas=Sum("ventas", default=0), total_dispensadas=Sum("dispensadas", default=0),
            total_salidas=Sum("salidas", default=0),
        )
        totales = {key.removeprefix("total_"): value for key, value in resumen.items()}
        totales["otras"] = totales["salidas"] - totales["ventas"] - totales["dispensadas"]
        sin_salida = medicamentos.filter(salidas=0).order_by("nombre", "pk")
        modos = {"ventas": "ventas", "dispensaciones": "dispensadas", "todas": "salidas"}
        modo = request.GET.get("tipo", "ventas")
        if modo not in modos:
            modo = "ventas"
        campo = modos[modo]
        ranking = list(medicamentos.filter(**{campo + "__gt": 0}).order_by("-" + campo, "nombre", "pk")[:10])
        for medicamento in ranking:
            medicamento.unidades_metrica = getattr(medicamento, campo)
        return render(request, "pages/farmatef/metricas.html", {
            "totales": totales, "tipo": modo, "ranking": ranking,
            "maximo": ranking[0].unidades_metrica if ranking else 1,
            "sin_salida": Paginator(sin_salida, 20).get_page(request.GET.get("page")),
        })
