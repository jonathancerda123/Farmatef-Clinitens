from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from FarmaTEFApp.models import (Medicamento, LoteInventario, MovimientoInventario,
                              SalaFarmacia, MuebleFarmacia, UbicacionMedicamento)
from deploy.render.cargar_arsenal_demo import cargar, catalogo, PREFIX


class CargaArsenalTests(TestCase):
    def setUp(self):
        self.owner = get_user_model().objects.create_superuser(username="admin", password="fixture-only")
        self.sala = SalaFarmacia.objects.create(propietario=self.owner, plano_bloqueado=True)
        self.mueble = MuebleFarmacia.objects.create(
            sala=self.sala, nombre="Estante deslizante 1", tipo="sliding", ancho_cm=140,
            alto_cm=190, fondo_cm=60, x_cm=10, y_cm=10, filas=7, columnas=3)
        self.previo = Medicamento.objects.create(nombre="PRUEBA Render ubicación 17-12", creado_por=self.owner)

    def test_vista_previa_no_escribe(self):
        self.assertEqual(cargar()["estado"], "vista_previa")
        self.assertEqual(Medicamento.objects.count(), 1)
        self.assertEqual(LoteInventario.objects.count(), 0)
        self.sala.refresh_from_db()
        self.assertEqual(self.sala.version, 0)

    def test_carga_alfabetica_auditada_y_reintento(self):
        result = cargar(apply=True)
        self.assertEqual(Medicamento.objects.count(), 364)
        self.assertEqual(LoteInventario.objects.count(), 363)
        self.assertEqual(MovimientoInventario.objects.count(), 363)
        self.assertEqual(UbicacionMedicamento.objects.count(), 363)
        self.assertTrue(Medicamento.objects.filter(pk=self.previo.pk).exists())
        byname = dict(Medicamento.objects.exclude(pk=self.previo.pk).values_list("nombre", "pk"))
        slots = []
        from FarmaTEFApp.geometria_sala import compartimentos
        expected_slots = compartimentos(self.mueble)
        for name, _ in catalogo():
            med = Medicamento.objects.get(pk=byname[name])
            self.assertGreaterEqual(med.precio, 100)
            self.assertLessEqual(med.precio, 20000)
            lot = med.lotes.get()
            self.assertTrue(lot.es_simulado)
            self.assertTrue(lot.numero_lote.startswith(PREFIX))
            self.assertGreater(lot.vence_el, timezone.localdate())
            mov = MovimientoInventario.objects.get(lote=lot)
            self.assertEqual((mov.saldo_anterior, mov.saldo_posterior), (0, lot.unidades))
            slots.append(expected_slots.index(med.ubicacion_farmacia.compartimento))
        self.assertEqual(slots, sorted(slots))
        self.assertEqual(set(slots), set(range(35)))
        self.assertEqual(sum(LoteInventario.objects.values_list("unidades", flat=True)), result["unidades"])
        self.assertEqual(cargar(apply=True)["estado"], "ya_cargado")
        self.assertEqual(LoteInventario.objects.count(), 363)
        self.mueble.refresh_from_db()
        self.sala.refresh_from_db()
        self.assertEqual((self.mueble.x_cm, self.mueble.y_cm, self.sala.plano_bloqueado), (10, 10, True))

    def test_error_revierte_toda_la_operacion(self):
        from FarmaTEFApp.movimientos import registrar_alta
        count = 0
        def fallo(lote, actor):
            nonlocal count
            count += 1
            if count == 10:
                raise RuntimeError("Fallo de ensayo")
            return registrar_alta(lote, actor)
        with patch("FarmaTEFApp.movimientos.registrar_alta", side_effect=fallo):
            with self.assertRaisesRegex(RuntimeError, "ensayo"):
                cargar(apply=True)
        self.assertEqual(Medicamento.objects.count(), 1)
        self.assertEqual(LoteInventario.objects.count(), 0)
        self.assertEqual(UbicacionMedicamento.objects.count(), 0)
        self.sala.refresh_from_db()
        self.assertEqual(self.sala.version, 0)

    def test_aborta_si_inventario_cambio(self):
        Medicamento.objects.create(nombre="Otro", creado_por=self.owner)
        with self.assertRaisesRegex(ValueError, "cambió"):
            cargar(apply=True)
        self.assertEqual(Medicamento.objects.count(), 2)
