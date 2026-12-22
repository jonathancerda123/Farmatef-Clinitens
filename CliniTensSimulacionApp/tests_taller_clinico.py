from datetime import timedelta
from unittest.mock import patch

from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from CliniTensDocenteApp.models import Curso
from core.test_helpers import usuario as _usuario
from functools import partial
usuario = partial(_usuario, carrera="ENFERMERIA")
from .forms import ContenidoLaboratorioDocenteForm
from .models import AtencionEnfermeria, CasoSimulacion, ParticipanteTaller, TallerClinico
from .taller_views import huella


class TallerClinicoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.docente = usuario("docente-taller", "MANAGER", area_docente="ENFERMERIA")
        cls.farmacia = usuario("docente-farmacia", "MANAGER", area_docente="FARMACIA")
        cls.ajeno = usuario("docente-ajeno", "MANAGER")
        cls.curso = Curso.objects.create(carrera="ENFERMERIA", nombre="Curso de práctica", creado_por=cls.docente)
        cls.curso.docentes_colaboradores.add(cls.ajeno)
        cls.caso = CasoSimulacion.objects.create(
            titulo="Caso del taller", creado_por=cls.docente, curso=cls.curso, publicado=True,
            paciente_codigo="SIM-00003821-0", paciente_nombre="Paciente del taller",
        )
        cls.otro = CasoSimulacion.objects.create(
            titulo="Caso fuera del taller", creado_por=cls.docente, curso=cls.curso, publicado=True,
            paciente_codigo="SIM-PRIVADO-001", paciente_nombre="Paciente fuera del taller",
        )

    def setUp(self):
        self.client.force_login(self.docente)
        self.gestion = reverse("clinitens_simulacion:taller_gestion")
        self.ingreso = reverse("clinitens_simulacion:taller_ingreso")
        self.practica = reverse("clinitens_simulacion:estudiante_casos")

    def crear_codigo(self):
        response = self.client.post(self.gestion, {"caso": self.caso.pk}, follow=True)
        codigo = response.context["codigo_generado"]
        self.assertRegex(codigo, r"^[ABCDEFGHJKMNPQRSTUVWXYZ23456789]{8}$")
        self.assertContains(response, codigo)
        self.assertNotContains(self.client.get(self.gestion), codigo)
        return codigo

    def test_ingresa_sin_matricula_y_persiste_identidad_solo_en_el_caso(self):
        codigo = self.crear_codigo()
        invitado = Client()
        self.assertRedirects(invitado.post(self.ingreso, {"codigo": codigo.lower(), "alias": "SIM Mesa 3"}), self.practica)
        participante = ParticipanteTaller.objects.get()
        self.assertNotEqual(TallerClinico.objects.get().huella_codigo, codigo)
        self.assertFalse(participante.usuario.has_usable_password())
        self.assertFalse(self.curso.estudiantes.filter(pk=participante.usuario_id).exists())
        self.assertContains(invitado.get(self.practica), self.caso.titulo)
        self.assertNotContains(invitado.get(self.practica), self.otro.titulo)
        ajeno = reverse("clinitens_simulacion:solicitud_laboratorio", args=[self.otro.pk])
        self.assertEqual(invitado.get(ajeno).status_code, 404)
        self.assertEqual(invitado.get(reverse("clinitensficha:ingreso")).status_code, 403)
        self.assertEqual(invitado.get(reverse("farmatef:practica_recetas")).status_code, 403)
        rae = reverse("clinitens_simulacion:enfermeria_inicio")
        self.assertEqual(invitado.post(rae, {"codigo": "SIM-00.003.821-0"}).status_code, 302)
        atencion = AtencionEnfermeria.objects.get()
        self.assertEqual(atencion.estudiante_id, participante.usuario_id)
        self.assertEqual(atencion.caso_id, self.caso.pk)
        self.assertEqual(invitado.get(reverse("clinitens_simulacion:enfermeria_pdf", args=[atencion.pk])).status_code, 200)

    def test_codigo_anterior_y_colision_con_codigo_breve(self):
        anterior = "A123456789ABCDEF"
        TallerClinico.objects.create(
            caso=self.caso, creado_por=self.docente, huella_codigo=huella(anterior),
            vence_en=timezone.now() + timedelta(hours=1),
        )
        with patch("CliniTensSimulacionApp.taller_views.generar_codigo_breve", return_value="ABCD2345"):
            self.assertEqual(self.crear_codigo(), "ABCD2345")
        with patch("CliniTensSimulacionApp.taller_views.generar_codigo_breve", side_effect=["ABCD2345", "XYZW6789"]):
            self.assertEqual(self.crear_codigo(), "XYZW6789")
        self.assertRedirects(Client().post(self.ingreso, {"codigo": anterior.lower(), "alias": "Mesa SIM"}), self.practica)
        self.assertEqual(TallerClinico.objects.count(), 3)

    def test_cierre_expiracion_y_cupo_bloquean_nuevos_ingresos(self):
        codigo = self.crear_codigo()
        invitado = Client()
        self.assertEqual(invitado.post(self.ingreso, {"codigo": codigo, "alias": "Mesa SIM"}).status_code, 302)
        taller = TallerClinico.objects.get()
        self.assertEqual(self.client.post(reverse("clinitens_simulacion:taller_cerrar", args=[taller.pk])).status_code, 302)
        self.assertRedirects(invitado.get(self.practica), self.ingreso)
        self.assertNotIn("participacion_taller", invitado.session)
        for campos in (
            {"cerrado_en": timezone.now()}, {"cerrado_en": None, "vence_en": timezone.now() - timedelta(minutes=1)},
            {"cerrado_en": None, "vence_en": timezone.now() + timedelta(minutes=5), "ingresos": 40},
        ):
            TallerClinico.objects.filter(pk=taller.pk).update(**campos)
            self.assertContains(Client().post(self.ingreso, {"codigo": codigo, "alias": "Otra mesa SIM"}), "Este código de taller no está disponible.")
        self.assertEqual(ParticipanteTaller.objects.count(), 1)

    def test_docente_ajeno_y_perfil_farmacia_no_gestionan_caso(self):
        self.client.force_login(self.ajeno)
        respuesta = self.client.post(self.gestion, {"caso": self.caso.pk})
        self.assertFalse(respuesta.context["form"].is_valid())
        self.client.force_login(self.farmacia)
        self.assertEqual(self.client.get(self.gestion).status_code, 403)
        self.assertFalse(TallerClinico.objects.exists())

    @override_settings(CLINITENS_TALLER_INVITADOS=False)
    def test_acceso_temporal_puede_permanecer_deshabilitado(self):
        self.assertEqual(self.client.get(self.gestion).status_code, 404)
        self.assertEqual(Client().get(self.ingreso).status_code, 404)

    def test_pauta_exige_todos_los_tubos_esperados_y_acepta_secuencia_valida(self):
        datos = {
            "escenario_laboratorio": "Ejercicio ficticio.",
            "ordenes": "Panel A | Muestra A | Tubo A\nPanel B | Muestra B | Tubo B",
            "examenes_esperados": "Panel A\nPanel B",
            "orden_esperado": "Muestra B | Tubo B",
        }
        invalida = ContenidoLaboratorioDocenteForm(datos, instance=self.caso)
        self.assertFalse(invalida.is_valid())
        self.assertIn("orden_esperado", invalida.errors)
        datos["orden_esperado"] += "\nMuestra A | Tubo A"
        valida = ContenidoLaboratorioDocenteForm(datos, instance=self.caso)
        self.assertTrue(valida.is_valid(), valida.errors)
        caso = valida.save()
        self.assertEqual(len(caso.pauta_laboratorio["examenes"]), 2)
        self.assertEqual([tubo["tubo"] for tubo in caso.pauta_laboratorio["tubos"]], ["Tubo B", "Tubo A"])
