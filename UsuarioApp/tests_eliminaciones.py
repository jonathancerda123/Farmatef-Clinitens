from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from CliniTensDocenteApp.models import CasoClinico, CodigoActividad, Curso
from CliniTensFichaApp.models import FichaClinica
from CliniTensSimulacionApp.models import AtencionDAU, AtencionEnfermeria, CasoSimulacion, IntentoSimulacion, ProcedimientoDAU
from FarmaTEFApp.models import EdicionInventario, LoteInventario, Medicamento, PracticaInventario
from core.test_helpers import usuario


class EliminacionesGestionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = usuario("eliminar-admin", "ADMIN")
        cls.docente = usuario("eliminar-docente", "MANAGER")
        cls.otro = usuario("eliminar-otro", "MANAGER")
        cls.alumno = usuario("eliminar-alumno")
        cls.curso = Curso.objects.create(carrera="ENFERMERIA", nombre="Curso SIM eliminación", creado_por=cls.docente)
        cls.curso.estudiantes.add(cls.alumno)
        cls.caso = CasoClinico.objects.create(titulo="Caso SIM", contenido="Práctica", creado_por=cls.docente)
        cls.codigo = CodigoActividad.objects.create(codigo="ELIM-SIM", caso_clinico=cls.caso, creado_por=cls.docente, activo=True)
        cls.sim = CasoSimulacion.objects.create(
            titulo="Simulación", curso=cls.curso, creado_por=cls.docente, publicado=True,
            paciente_codigo="SIM-ELIM", paciente_nombre="Paciente SIM",
        )

    def test_retirar_y_restaurar_medicamento_con_historial(self):
        medicamento = Medicamento.objects.create(nombre="Producto SIM", creado_por=self.docente)
        lote = LoteInventario.objects.create(
            medicamento=medicamento, registrado_por=self.docente, numero_lote="SIM-1",
            vence_el=timezone.localdate() + timedelta(days=15), unidades=20,
        )
        url = reverse("farmatef:estado_medicamento", args=[medicamento.pk])
        inventario = reverse("farmatef:inventario")
        self.client.force_login(self.docente)
        self.assertContains(self.client.get(inventario), "Eliminar Producto SIM")
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertRedirects(self.client.post(url, {"accion": "retirar"}), inventario)
        self.assertNotContains(self.client.get(inventario), "Producto SIM")
        self.assertContains(self.client.get(inventario, {"retirados": "1"}), "Producto SIM")
        self.assertEqual(EdicionInventario.objects.get().cambios["activo"]["nuevo"], "Retirado")
        self.assertRedirects(self.client.post(url, {"accion": "retirar"}), inventario)
        self.assertEqual(EdicionInventario.objects.count(), 1)
        self.assertRedirects(self.client.post(url, {"accion": "restaurar"}), inventario)
        medicamento.refresh_from_db()
        lote.refresh_from_db()
        self.assertTrue(medicamento.activo)
        self.assertEqual(lote.unidades, 20)
        self.assertEqual(EdicionInventario.objects.count(), 2)
        practica = PracticaInventario.objects.create(
            codigo="ELIM2345", curso=self.curso, docente=self.docente,
            vence_en=timezone.now() + timedelta(hours=1),
        )
        self.client.force_login(self.alumno)
        self.client.post(reverse("farmatef:ingresar_inventario"), {"codigo": practica.codigo})
        self.assertEqual(self.client.post(url, {"accion": "retirar"}).status_code, 403)

    def test_fichas_propias_y_evaluaciones_protegidas(self):
        ficha = FichaClinica.objects.create(codigo_actividad=self.codigo, estudiante=self.alumno, docente=self.docente)
        propia = reverse("clinitensficha:eliminar_borrador", args=[ficha.pk])
        self.client.force_login(self.otro)
        self.assertEqual(self.client.post(propia).status_code, 404)
        self.client.force_login(self.alumno)
        self.assertRedirects(self.client.post(propia), reverse("clinitensficha:ingreso"))
        self.assertFalse(FichaClinica.objects.filter(pk=ficha.pk).exists())
        ficha = FichaClinica.objects.create(
            codigo_actividad=self.codigo, estudiante=self.alumno, docente=self.docente, estado="ENVIADA",
        )
        docente = reverse("clinitensdocente:ficha_eliminar", args=[ficha.pk])
        self.client.force_login(self.otro)
        self.assertEqual(self.client.post(docente).status_code, 404)
        self.client.force_login(self.docente)
        FichaClinica.objects.filter(pk=ficha.pk).update(estado="CALIFICADA")
        self.assertEqual(self.client.post(docente).status_code, 302)
        self.assertTrue(FichaClinica.objects.filter(pk=ficha.pk).exists())
        FichaClinica.objects.filter(pk=ficha.pk).update(estado="ENVIADA")
        self.assertEqual(self.client.post(docente).status_code, 302)
        self.assertFalse(FichaClinica.objects.filter(pk=ficha.pk).exists())

    def test_codigo_caso_y_cuenta_sin_referencias(self):
        self.client.force_login(self.docente)
        codigo_url = reverse("clinitensdocente:codigo_eliminar", args=[self.codigo.pk])
        self.client.post(codigo_url)
        self.assertTrue(CodigoActividad.objects.filter(pk=self.codigo.pk).exists())
        CodigoActividad.objects.filter(pk=self.codigo.pk).update(activo=False)
        self.client.post(codigo_url)
        self.assertFalse(CodigoActividad.objects.filter(pk=self.codigo.pk).exists())
        caso_url = reverse("clinitens_simulacion:eliminar_caso", args=[self.sim.pk])
        self.client.force_login(self.otro)
        self.assertEqual(self.client.post(caso_url).status_code, 404)
        IntentoSimulacion.objects.create(caso=self.sim, estudiante=self.alumno)
        self.client.force_login(self.docente)
        self.client.post(caso_url)
        self.assertTrue(CasoSimulacion.objects.filter(pk=self.sim.pk).exists())
        cuenta = usuario("eliminar-vacia")
        cuenta.is_active = False
        cuenta.save(update_fields=["is_active"])
        self.client.force_login(self.admin)
        self.client.post(reverse("UserDelete", args=[cuenta.pk]))
        self.assertFalse(type(cuenta).objects.filter(pk=cuenta.pk).exists())
        self.alumno.is_active = False
        self.alumno.save(update_fields=["is_active"])
        self.client.post(reverse("UserDelete", args=[self.alumno.pk]))
        self.assertTrue(type(self.alumno).objects.filter(pk=self.alumno.pk).exists())
        propietario = usuario("eliminar-propietario", "MANAGER")
        Curso.objects.create(carrera="ENFERMERIA", nombre="Curso de propietario inactivo", creado_por=propietario)
        propietario.is_active = False
        propietario.save(update_fields=["is_active"])
        self.client.post(reverse("UserDelete", args=[propietario.pk]))
        self.assertTrue(type(propietario).objects.filter(pk=propietario.pk).exists())
        self.assertEqual(self.client.post(reverse("UserDelete", args=[self.admin.pk])).status_code, 403)

    def test_borradores_clinicos_y_atenciones_finalizadas(self):
        rae = AtencionEnfermeria.objects.create(caso=self.sim, estudiante=self.alumno)
        dau = AtencionDAU.objects.create(caso=self.sim, estudiante=self.alumno)
        self.client.force_login(self.alumno)
        rae_url = reverse("clinitens_simulacion:enfermeria_eliminar", args=[rae.pk])
        dau_url = reverse("clinitens_simulacion:dau_eliminar", args=[dau.pk])
        self.assertContains(self.client.get(reverse("clinitens_simulacion:enfermeria_historial")), "Eliminar borrador")
        self.assertContains(self.client.get(reverse("clinitens_simulacion:dau_historial")), "Eliminar borrador")
        AtencionEnfermeria.objects.filter(pk=rae.pk).update(finalizada=True)
        self.client.post(rae_url)
        self.assertTrue(AtencionEnfermeria.objects.filter(pk=rae.pk).exists())
        AtencionEnfermeria.objects.filter(pk=rae.pk).update(finalizada=False)
        self.client.post(rae_url)
        self.assertFalse(AtencionEnfermeria.objects.filter(pk=rae.pk).exists())
        self.client.post(dau_url)
        self.assertFalse(AtencionDAU.objects.filter(pk=dau.pk).exists())
