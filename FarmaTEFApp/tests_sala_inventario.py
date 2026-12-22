import json
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from core.test_helpers import usuario
from .models import Medicamento, LoteInventario, UbicacionMedicamento, Dispensacion
from .sala import guardar_sala, asignar_ubicacion
from .tests_sala import plano


class InventarioSalaDocenteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin=usuario("admin069","ADMIN")
        cls.a=usuario("far069","MANAGER",area_docente="FARMACIA")
        cls.b=usuario("ambos069","MANAGER",area_docente="AMBOS")
        cls.enf=usuario("enf069","MANAGER",area_docente="ENFERMERIA")
        cls.student=usuario("alumno069",carrera="FARMACIA")
        cls.med=Medicamento.objects.create(nombre="Medicamento compartido",creado_por=cls.admin)
        cls.otro=Medicamento.objects.create(nombre="Otro inventario",creado_por=cls.a)
        cls.inactivo=Medicamento.objects.create(nombre="Retirado",creado_por=cls.admin,activo=False)
        cls.lote=LoteInventario.objects.create(medicamento=cls.med,numero_lote="SIM069",unidades=21,vence_el=timezone.localdate(),registrado_por=cls.admin)
        cls.room=guardar_sala(cls.admin,cls.admin,json.dumps(plano()),0)
        cls.mueble=cls.room.muebles.get()
        asignar_ubicacion(cls.admin,cls.admin,cls.med.pk,cls.mueble.pk,"A-2",cls.room.version)

    def test_ambas_areas_docentes_ven_mismos_productos_que_inventario(self):
        for user in [self.a,self.b]:
            self.client.force_login(user)
            inventory=self.client.get(reverse("farmatef:inventario"))
            r=self.client.get(reverse("farmatef:configurar_sala"))
            self.assertEqual({m.pk for m in inventory.context["medicamentos"]},{m["id"] for m in r.context["productos_sala"]})
            self.assertNotContains(r,"Retirado")
            self.assertNotContains(r,'id="sala-config-form"')
            self.assertFalse(r.context["datos_sala"]["docente"])
            product=next(m for m in r.context["productos_sala"] if m["id"]==self.med.pk)
            self.assertEqual((product["mueble_id"],product["compartimento"],product["stock"]),(self.mueble.pk,"A-2",21))

    def test_localizador_y_parametro_de_medicamento_conservan_mismo_ambito(self):
        self.client.force_login(self.a)
        for url in [reverse("farmatef:localizar_inventario",args=[self.med.pk]),reverse("farmatef:configurar_sala")+"?medicamento="+str(self.med.pk)]:
            r=self.client.get(url);self.assertEqual(r.status_code,200)
            self.assertEqual({m["id"] for m in r.context["productos_sala"]},{self.med.pk,self.otro.pk})
            self.assertEqual(r.context["datos_sala"]["localizar"],self.med.pk)

    def test_no_escritura_stock_ubicaciones_ni_edicion_docente(self):
        before=list(UbicacionMedicamento.objects.values_list("pk","medicamento_id","mueble_id","compartimento"))
        self.client.force_login(self.a)
        self.client.get(reverse("farmatef:configurar_sala"))
        self.assertEqual(self.client.post(reverse("farmatef:configurar_sala"),{"accion":"asignar","medicamento":self.med.pk}).status_code,403)
        self.lote.refresh_from_db();self.assertEqual(self.lote.unidades,21)
        self.assertEqual(before,list(UbicacionMedicamento.objects.values_list("pk","medicamento_id","mueble_id","compartimento")))
        self.assertFalse(Dispensacion.objects.exists())

    def test_alumnos_no_adquieren_catalogo_docente_y_enfermeria_denegada(self):
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(reverse("farmatef:sala")).context["productos_sala"],[])
        self.assertEqual(self.client.get(reverse("farmatef:configurar_sala")).status_code,403)
        self.client.force_login(self.enf)
        self.assertEqual(self.client.get(reverse("farmatef:configurar_sala")).status_code,403)
