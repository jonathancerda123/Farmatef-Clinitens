from datetime import timedelta
from uuid import uuid4

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from core.test_helpers import usuario as _usuario
from functools import partial
usuario = partial(_usuario, carrera="FARMACIA")
from .models import LoteInventario, Medicamento
from .movimientos import mover_stock


class MetricasTests(TestCase):
    def setUp(self):
        self.docente = usuario("metricas", "MANAGER", area_docente="FARMACIA")
        self.otro = usuario("metricas_otro", "MANAGER", area_docente="FARMACIA")
        self.med = Medicamento.objects.create(nombre="Medicamento SIM", creado_por=self.docente)
        self.sin = Medicamento.objects.create(nombre="Sin salida SIM", creado_por=self.docente)
        self.ajeno = Medicamento.objects.create(nombre="Privado SIM", creado_por=self.otro)
        self.url = reverse("farmatef:metricas")
        self.client.force_login(self.docente)

    def lote(self, medicamento, nombre):
        return LoteInventario.objects.create(
            medicamento=medicamento, registrado_por=medicamento.creado_por, numero_lote=nombre, unidades=100,
            vence_el=timezone.localdate() + timedelta(days=90),
        )

    def test_cantidades_por_motivo_varios_lotes_e_inactivos(self):
        a = self.lote(self.med, "SIM-A")
        b = self.lote(self.med, "SIM-B")
        for lote, sentido, cantidad, motivo in [
            (a, "salida", 3, "venta"), (b, "salida", 4, "venta"),
            (a, "salida", 5, "dispensacion"), (b, "salida", 2, "ajuste"),
            (a, "entrada", 10, "ingreso"),
        ]:
            mover_stock(self.docente, lote.pk, sentido, cantidad, motivo, "", uuid4())
        self.med.activo = False
        self.med.save(update_fields=["activo"])
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["totales"], {"ventas": 7, "dispensadas": 5, "salidas": 14, "otras": 2})
        self.assertEqual(response.context["ranking"][0].unidades_metrica, 7)
        self.assertCountEqual(list(response.context["sin_salida"]), [self.sin, self.ajeno])
        self.assertContains(response, "Privado SIM")
        self.assertEqual(self.client.get(self.url, {"tipo": "dispensaciones"}).context["ranking"][0].unidades_metrica, 5)
        self.assertEqual(self.client.get(self.url, {"tipo": "todas"}).context["ranking"][0].unidades_metrica, 14)

    def test_vacio_paginacion_y_administrador(self):
        response = self.client.get(self.url, {"tipo": "invalido", "page": "x"})
        self.assertEqual(response.context["tipo"], "ventas")
        self.assertEqual(response.context["ranking"], [])
        self.assertEqual(response.context["sin_salida"].paginator.count, 3)
        self.client.force_login(usuario("metricas_admin", "ADMIN"))
        self.assertEqual(self.client.get(self.url).context["sin_salida"].paginator.count, 3)

    def test_permiso_url_directa(self):
        self.client.logout()
        self.assertEqual(self.client.get(self.url).status_code, 302)
        for user in [
            usuario("metricas_alumno"),
            usuario("metricas_enfermeria", "MANAGER", area_docente="ENFERMERIA"),
        ]:
            self.client.force_login(user)
            self.assertEqual(self.client.get(self.url).status_code, 403)
