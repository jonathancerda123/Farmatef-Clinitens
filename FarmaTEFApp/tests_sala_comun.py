import json
from django.test import TestCase
from django.urls import reverse
from django.core.exceptions import PermissionDenied, ValidationError
from core.test_helpers import usuario
from .models import SalaFarmacia, MuebleFarmacia, UbicacionMedicamento, Medicamento, LoteInventario, Dispensacion
from .sala import sala_comun, datos_sala, guardar_sala, asignar_ubicacion, alternar_candado
from .tests_sala import plano
from django.utils import timezone


class SalaComunTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin=usuario("admin068","ADMIN")
        cls.a=usuario("doca068","MANAGER",area_docente="FARMACIA")
        cls.b=usuario("docb068","MANAGER",area_docente="AMBOS")
        cls.student=usuario("alumno068",carrera="FARMACIA")
        cls.med=Medicamento.objects.create(nombre="Ficticio",creado_por=cls.a)
        cls.lote=LoteInventario.objects.create(medicamento=cls.med,numero_lote="SIM068",unidades=19,vence_el=timezone.localdate(),registrado_por=cls.a)

    def crear(self):
        return guardar_sala(self.admin,self.admin,json.dumps(plano()),0)

    def test_todos_consultan_misma_geometria_sin_crear_copias(self):
        room=self.crear()
        expected=datos_sala(self.admin)["muebles"]
        for user in [self.admin,self.a,self.b,self.student]:
            self.client.force_login(user)
            url=reverse("farmatef:sala" if user==self.student else "farmatef:configurar_sala")
            response=self.client.get(url)
            self.assertEqual(response.status_code,200)
            self.assertEqual(response.context["datos_sala"]["muebles"],expected)
            if user!=self.admin:
                self.assertNotContains(response,'id="sala-config-form"')
                self.assertNotContains(response,'data-gestion="true"')
                self.assertFalse(response.context["datos_sala"]["docente"])
        self.assertEqual(SalaFarmacia.objects.count(),1)

    def test_get_no_crea_plano_y_alumno_sin_cursos_ve_plano(self):
        self.client.force_login(self.a)
        self.assertEqual(self.client.get(reverse("farmatef:configurar_sala")).status_code,200)
        self.assertFalse(SalaFarmacia.objects.exists())
        self.crear();self.client.force_login(self.student)
        r=self.client.get(reverse("farmatef:sala"))
        self.assertTrue(r.context["datos_sala"]["configurada"])
        self.assertEqual(r.context["datos_sala"]["productos"],[])

    def test_docentes_no_escriben_por_post_ni_servicio(self):
        room=self.crear()
        for actor in [self.a,self.b]:
            self.client.force_login(actor)
            for action in ["guardar_sala","candado","asignar"]:
                self.assertEqual(self.client.post(reverse("farmatef:configurar_sala"),{"accion":action,"version":room.version}).status_code,403)
            for fn,args in [(guardar_sala,(json.dumps(plano()),room.version)),(alternar_candado,(room.version,)),(asignar_ubicacion,(self.med.pk,room.muebles.get().pk,"A-2",room.version))]:
                with self.assertRaises(PermissionDenied):fn(actor,actor,*args)
        room.refresh_from_db();self.assertEqual(room.version,1)

    def test_admin_ubica_inventarios_distintos_en_mismo_plano_sin_tocar_stock(self):
        room=self.crear()
        asignar_ubicacion(self.admin,self.a,self.med.pk,room.muebles.get().pk,"A-2",room.version)
        self.assertEqual(datos_sala(self.a)["productos"][0]["mueble_id"],room.muebles.get().pk)
        self.lote.refresh_from_db();self.assertEqual(self.lote.unidades,19)
        self.assertEqual(Dispensacion.objects.count(),0)
        self.assertEqual(self.med.creado_por_id,self.a.pk)

    def test_legado_conserva_id_muebles_y_ubicaciones_sin_reasignar(self):
        legacy=SalaFarmacia.objects.create(propietario=self.a,plano_bloqueado=True)
        m=MuebleFarmacia.objects.create(sala=legacy,**{k:v for k,v in plano()["muebles"][0].items() if k!="id"})
        u=UbicacionMedicamento.objects.create(medicamento=self.med,mueble=m,compartimento="A-2")
        other=SalaFarmacia.objects.create(propietario=self.b)
        self.assertEqual(sala_comun().pk,legacy.pk)
        self.assertEqual(datos_sala(self.b)["muebles"][0]["id"],m.pk)
        alternar_candado(self.admin,self.admin,0)
        self.assertEqual(SalaFarmacia.objects.count(),2)
        u.refresh_from_db();self.assertEqual(u.mueble_id,m.pk)
        other.refresh_from_db();self.assertEqual(other.version,0)

    def test_admin_no_puede_asignar_a_mueble_de_plano_heredado_ajeno(self):
        room=self.crear()
        other=SalaFarmacia.objects.create(propietario=self.b)
        m=MuebleFarmacia.objects.create(sala=other,**{k:v for k,v in plano()["muebles"][0].items() if k!="id"})
        with self.assertRaises(ValidationError):asignar_ubicacion(self.admin,self.a,self.med.pk,m.pk,"A-2",room.version)
        self.assertFalse(UbicacionMedicamento.objects.exists())

    def test_inventario_usa_ubicacion_comun_de_otro_propietario(self):
        room=self.crear();asignar_ubicacion(self.admin,self.a,self.med.pk,room.muebles.get().pk,"A-2",room.version)
        self.client.force_login(self.a)
        response=self.client.get(reverse("farmatef:inventario"))
        self.assertContains(response,"Estante 1")
        self.assertContains(response,"Ver en plano 3D")
