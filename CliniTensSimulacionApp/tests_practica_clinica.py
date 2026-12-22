from django.test import TestCase
from django.urls import reverse

from CliniTensDocenteApp.models import Curso
from core.test_helpers import usuario as _usuario
from functools import partial
usuario = partial(_usuario, carrera="ENFERMERIA")
from .models import CasoSimulacion, IntentoSimulacion, SolicitudLaboratorioSimulada
from .laboratorio_pdf import opciones_por_muestra


class PracticaClinicaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        docente = usuario("docente-practica", "MANAGER")
        cls.alumno = usuario("alumno-practica")
        cls.ajeno = usuario("ajeno-practica")
        curso = Curso.objects.create(carrera="ENFERMERIA", nombre="Taller de prueba", creado_por=docente)
        curso.estudiantes.add(cls.alumno)
        cls.caso = CasoSimulacion.objects.create(
            curso=curso, creado_por=docente, titulo="Caso de práctica", publicado=True,
            paciente_codigo="SIM-00003821-0", paciente_nombre="Paciente SIM",
            ordenes_laboratorio=[
                {"id": "examen-1", "examen": "Examen 1", "muestra": "Muestra 1", "tubo": "Tubo de prueba 1"},
                {"id": "examen-2", "examen": "Examen 2", "muestra": "Muestra 2", "tubo": "Tubo de prueba 2"},
            ],
            documentos_diagnosticos=[{"id": "documento", "tipo": "informe", "titulo": "Informe ficticio", "contenido": "Descripción SIM"}],
            pauta_laboratorio={
                "examenes": ["examen-1", "examen-2"],
                "tubos": [{"muestra": "Muestra 1", "tubo": "Tubo de prueba 1"}, {"muestra": "Muestra 2", "tubo": "Tubo de prueba 2"}],
            },
        )

    def setUp(self):
        self.client.force_login(self.alumno)
        self.lab = reverse("clinitens_simulacion:solicitud_laboratorio", args=[self.caso.pk])
        self.cad = reverse("clinitens_simulacion:etapa", args=[self.caso.pk, "diagnostico"])

    def test_entrada_cad_muestra_los_tres_accesos_sin_ampliar_permisos(self):
        entrada = reverse("clinitens_simulacion:modulo", args=["diagnostico"])
        general = reverse("clinitens_simulacion:estudiante_casos")
        dau = reverse("clinitens_simulacion:dau_inicio")
        accesos = (dau, self.lab, self.cad)
        for url in (entrada, general):
            with self.subTest(url=url):
                respuesta = self.client.get(url)
                for acceso in accesos:
                    self.assertContains(respuesta, f'href="{acceso}"', count=1)
        self.assertRedirects(self.client.post(entrada, {
            "codigo": self.caso.paciente_codigo, "destino": "diagnostico",
        }), self.cad)
        self.assertContains(self.client.get(self.cad), f'href="{general}"')
        laboratorio = self.client.get(reverse("clinitens_simulacion:modulo", args=["laboratorio"]))
        self.assertContains(laboratorio, f'href="{self.lab}"', count=1)
        self.assertNotContains(laboratorio, f'href="{dau}"')
        self.assertNotContains(laboratorio, f'href="{self.cad}"')
        self.client.force_login(self.ajeno)
        respuesta = self.client.get(entrada)
        self.assertNotContains(respuesta, self.caso.titulo)
        self.assertEqual(self.client.get(self.cad).status_code, 404)
        self.assertEqual(self.client.get(self.lab).status_code, 404)

    def test_paciente_examenes_tubos_secuencia_y_orden_emitida(self):
        self.assertRedirects(self.client.post(self.lab, {"paso": "emitir"}), self.lab)
        response = self.client.post(self.lab, {"paso": "paciente", "codigo": "SIM-FALSO"})
        self.assertContains(response, "El código SIM no corresponde", status_code=400)
        entrada = reverse("clinitens_simulacion:modulo", args=["laboratorio"])
        self.assertRedirects(
            self.client.post(entrada, {"codigo": self.caso.paciente_codigo.lower(), "destino": "laboratorio"}),
            self.lab + "?paso=examenes",
        )
        seleccion = self.client.get(self.lab + "?paso=examenes")
        self.assertContains(seleccion, "Panel de práctica SIM A")
        self.assertContains(seleccion, 'data-name="Examen 1"')
        self.assertContains(seleccion, 'id="lab-selected-list"')
        self.assertNotContains(seleccion, "Tubo de prueba 1")
        self.assertRedirects(self.client.post(self.lab, {
            "paso": "examenes", "examenes": ["examen-1", "examen-2"], "prioridad": "RUTINA",
        }), self.lab + "?paso=tubos")
        self.assertRedirects(self.client.post(self.lab, {"paso": "emitir"}), self.lab + "?paso=tubos")
        self.assertContains(self.client.post(self.lab, {
            "paso": "tubos", "examen-1": "Tubo de prueba 2", "examen-2": "Tubo de prueba 2",
        }), "Revisa la elección", status_code=400)
        self.assertRedirects(self.client.post(self.lab, {
            "paso": "tubos", "examen-1": "Tubo de prueba 1", "examen-2": "Tubo de prueba 2",
        }), self.lab + "?paso=resumen")
        resumen = self.client.get(self.lab + "?paso=resumen")
        self.assertNotContains(resumen, "Retroalimentación de la práctica")
        tubos = resumen.context["tubos"]
        primero, segundo = [tubo["id"] for tubo in tubos]
        self.assertContains(self.client.post(self.lab, {
            "paso": "emitir", primero: 1, segundo: 1,
        }), "Asigna una posición distinta", status_code=400)
        self.assertFalse(SolicitudLaboratorioSimulada.objects.exists())
        self.assertEqual(self.client.post(self.lab, {"paso": "emitir", primero: 2, segundo: 1}).status_code, 302)
        orden = SolicitudLaboratorioSimulada.objects.get(estudiante=self.alumno, caso=self.caso)
        self.assertEqual([row["id"] for row in orden.examenes], ["examen-2", "examen-1"])
        self.assertTrue(orden.retroalimentacion["examenes_correctos"])
        self.assertFalse(orden.retroalimentacion["orden_correcto"])
        grupos = opciones_por_muestra(orden)
        self.assertEqual(grupos["Muestra 1"], [(self.caso.ordenes_laboratorio[0], True)])
        self.assertTrue(all(not seleccionado for _, seleccionado in grupos["Paneles educativos"]))
        self.assertContains(self.client.get(self.lab + f"?orden={orden.pk}"), "Hay diferencias con la pauta")
        etiquetas = reverse("clinitens_simulacion:etiquetas_orden_laboratorio", args=[orden.pk])
        self.assertEqual([row["tubo"] for row in self.client.get(etiquetas).context["tubos"]], ["Tubo de prueba 2", "Tubo de prueba 1"])
        pdf = reverse("clinitens_simulacion:orden_laboratorio_pdf", args=[orden.pk])
        self.assertTrue(self.client.get(pdf).content.startswith(b"%PDF-"))
        self.client.post(self.lab, {"paso": "emitir", primero: 2, segundo: 1})
        self.assertEqual(SolicitudLaboratorioSimulada.objects.count(), 1)
        self.client.force_login(self.ajeno)
        for url in (self.lab, etiquetas, pdf):
            self.assertEqual(self.client.get(url).status_code, 404)

    def test_diagnostico_localiza_paciente_y_marca_solo_el_resultado_del_caso(self):
        entrada = reverse("clinitens_simulacion:estudiante_casos")
        datos = {"codigo": self.caso.paciente_codigo, "destino": "diagnostico"}
        self.assertRedirects(self.client.post(entrada, datos), self.cad)
        self.assertContains(self.client.get(self.cad), self.caso.paciente_codigo)
        self.assertEqual(self.client.post(self.cad, {"documento_id": "no-existe"}).status_code, 404)
        self.assertRedirects(self.client.post(self.cad, {"documento_id": "documento"}), self.cad)
        self.assertEqual(IntentoSimulacion.objects.get(estudiante=self.alumno).documentos_diagnosticos_revisados, ["documento"])
        self.assertContains(self.client.get(self.cad), "Revisado en tu práctica")
        self.client.force_login(self.ajeno)
        self.assertContains(self.client.post(entrada, datos), "No encontramos ese código SIM", status_code=400)
        self.assertEqual(self.client.get(self.cad).status_code, 404)
        self.assertEqual(self.client.post(self.cad, {"documento_id": "documento"}).status_code, 404)
