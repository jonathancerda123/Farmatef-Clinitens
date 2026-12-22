from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from CliniTensDocenteApp.models import Curso
from core.test_helpers import usuario as _usuario
from functools import partial
usuario = partial(_usuario, carrera="FARMACIA")
from .models import EdicionInventario, LoteInventario, Medicamento, MovimientoInventario, PracticaInventario


class PracticaInventarioTests(TestCase):
    def setUp(self):
        self.docente = usuario("inventario-docente", "MANAGER", area_docente="FARMACIA")
        self.colega = usuario("inventario-colega", "MANAGER", area_docente="FARMACIA")
        self.enfermeria = usuario("inventario-enfermeria", "MANAGER", area_docente="ENFERMERIA")
        self.alumno = usuario("inventario-alumno")
        self.externo = usuario("inventario-externo")
        self.curso = Curso.objects.create(carrera="FARMACIA", nombre="Práctica farmacia", creado_por=self.docente)
        self.curso.estudiantes.add(self.alumno)
        self.med = Medicamento.objects.create(nombre="Producto compartido", creado_por=self.colega, precio=100)
        self.lote = LoteInventario.objects.create(
            medicamento=self.med, registrado_por=self.colega, numero_lote="SIM-PRACTICA",
            unidades=10, vence_el=timezone.localdate() + timedelta(days=30),
        )
        self.gestion = reverse("farmatef:practicas_inventario")
        self.ingreso = reverse("farmatef:ingresar_inventario")
        self.inventario = reverse("farmatef:inventario")
        self.movimientos = reverse("farmatef:movimientos")
        self.editar = reverse("farmatef:editar_medicamento", args=[self.med.pk])

    def abrir(self):
        self.client.force_login(self.docente)
        self.assertRedirects(self.client.post(self.gestion, {"curso": self.curso.pk, "minutos": 60}), self.gestion)
        practica = PracticaInventario.objects.get()
        self.assertRegex(practica.codigo, r"^[ABCDEFGHJKMNPQRSTUVWXYZ23456789]{8}$")
        return practica

    def probar_edicion(self):
        form = self.client.get(self.editar).context["form"]
        datos = {campo.name: campo.value() for campo in form if campo.value() is not None}
        datos["precio"] = 200
        self.assertRedirects(self.client.post(self.editar, datos), self.inventario)
        return datos

    def test_acceso_temporal_y_auditoria_compartida(self):
        practica = self.abrir()
        self.assertTrue(practica.abierta)
        self.assertContains(self.client.get(self.inventario), self.med.nombre)
        self.client.force_login(self.externo)
        self.assertContains(self.client.post(self.ingreso, {"codigo": practica.codigo}), "Código no disponible")
        self.assertRedirects(self.client.get(self.inventario), self.ingreso)
        self.client.force_login(self.alumno)
        self.assertRedirects(self.client.get(self.inventario), self.ingreso)
        self.assertRedirects(self.client.post(self.ingreso, {"codigo": practica.codigo.lower()}), self.inventario)
        response = self.client.get(self.inventario)
        self.assertContains(response, self.med.nombre)
        self.assertContains(response, practica.codigo)
        self.assertNotContains(response, "Registrar medicamento o lote")
        self.assertEqual(self.client.post(reverse("farmatef:registro_inventario"), {}).status_code, 403)
        datos = self.probar_edicion()
        token = self.client.get(self.movimientos).context["form"].initial["token"]
        movimiento = {"lote": self.lote.pk, "sentido": "salida", "cantidad": 2, "motivo": "venta", "token": token}
        self.assertRedirects(self.client.post(self.movimientos, movimiento), self.movimientos)
        self.assertRedirects(self.client.post(self.movimientos, movimiento), self.movimientos)
        self.lote.refresh_from_db()
        self.assertEqual(self.lote.unidades, 8)
        self.assertEqual(MovimientoInventario.objects.get().practica, practica)
        self.assertEqual(MovimientoInventario.objects.get().actor, self.alumno)
        self.assertEqual(EdicionInventario.objects.get().practica, practica)
        self.assertEqual(EdicionInventario.objects.get().actor, self.alumno)
        self.client.force_login(self.colega)
        self.assertContains(self.client.get(self.movimientos), practica.codigo)
        self.assertContains(self.client.get(self.movimientos), self.alumno.username)
        self.assertContains(self.client.get(self.movimientos, {"motivo": "edicion"}), "100 → 200")
        self.client.force_login(self.enfermeria)
        self.assertEqual(self.client.get(self.inventario).status_code, 403)
        self.client.force_login(self.alumno)
        self.client.post(self.ingreso, {"codigo": practica.codigo})
        practica.vence_en = timezone.now() - timedelta(seconds=1)
        practica.save(update_fields=["vence_en"])
        self.assertEqual(self.client.post(self.editar, datos).status_code, 403)
        self.assertEqual(self.client.post(self.movimientos, movimiento).status_code, 403)
        self.assertRedirects(self.client.get(self.inventario), self.ingreso)

    def test_cierre_y_matricula_revocan_acceso(self):
        practica = self.abrir()
        self.client.force_login(self.colega)
        self.assertEqual(self.client.post(self.gestion, {"accion": "cerrar", "practica": practica.pk}).status_code, 404)
        self.client.force_login(self.alumno)
        self.client.post(self.ingreso, {"codigo": practica.codigo})
        self.curso.estudiantes.remove(self.alumno)
        self.assertRedirects(self.client.get(self.inventario), self.ingreso)
        self.curso.estudiantes.add(self.alumno)
        self.client.force_login(self.docente)
        self.assertRedirects(self.client.post(self.gestion, {"accion": "cerrar", "practica": practica.pk}), self.gestion)
        self.client.force_login(self.alumno)
        self.assertContains(self.client.post(self.ingreso, {"codigo": practica.codigo}), "Código no disponible")

    def test_codigo_anterior_y_reintento_de_colision(self):
        antigua = PracticaInventario.objects.create(
            codigo="A123456789BC", curso=self.curso, docente=self.docente,
            vence_en=timezone.now() + timedelta(minutes=60),
        )
        PracticaInventario.objects.create(
            codigo="ABCD2345", curso=self.curso, docente=self.docente,
            vence_en=timezone.now() + timedelta(minutes=60),
        )
        self.client.force_login(self.docente)
        nueva = {"curso": self.curso.pk, "minutos": 60}
        with patch("FarmaTEFApp.views_practica_inventario.generar_codigo_breve", side_effect=["ABCD2345", "XYZW6789"]):
            self.assertRedirects(self.client.post(self.gestion, nueva), self.gestion)
        self.assertEqual(PracticaInventario.objects.count(), 3)
        self.client.force_login(self.alumno)
        self.assertRedirects(self.client.post(self.ingreso, {"codigo": antigua.codigo.lower()}), self.inventario)
