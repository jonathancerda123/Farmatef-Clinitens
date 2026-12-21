from datetime import date

from django.test import TestCase, Client
from django.urls import reverse

from core.test_helpers import usuario
from .models import CasoClinico, CasoMultimedia, Paciente, PacienteMultimedia


class AdjuntosIndividualesTests(TestCase):
    def setUp(self):
        self.docente = usuario('propietario', 'MANAGER')
        self.otro = usuario('ajeno', 'MANAGER')
        self.alumno = usuario('alumno')
        self.admin = usuario('admin', 'ADMIN')
        self.caso = CasoClinico.objects.create(titulo='Fixture', contenido='Texto', creado_por=self.docente)
        self.uno = CasoMultimedia.objects.create(caso=self.caso, archivo='clinitens/casos/fixture-a.png')
        self.dos = CasoMultimedia.objects.create(caso=self.caso, archivo='clinitens/casos/fixture-b.png')
        self.url = reverse('clinitensdocente:caso_adjunto_retirar', args=[self.uno.pk])

    def test_confirmacion_no_borra_y_post_retira_solo_uno(self):
        self.client.force_login(self.docente)
        response = self.client.get(self.url)
        self.assertContains(response, 'Confirmar retiro')
        self.assertTrue(CasoMultimedia.objects.filter(pk=self.uno.pk).exists())
        edit = self.client.get(reverse('clinitensdocente:caso_editar', args=[self.caso.pk]))
        self.assertContains(edit, self.url)
        self.assertEqual(self.client.post(self.url).status_code, 302)
        self.assertFalse(CasoMultimedia.objects.filter(pk=self.uno.pk).exists())
        self.assertTrue(CasoMultimedia.objects.filter(pk=self.dos.pk).exists())
        self.assertTrue(CasoClinico.objects.filter(pk=self.caso.pk).exists())
        self.assertEqual(self.client.post(self.url).status_code, 404)
        self.assertEqual(self.client.get('/media/clinitens/casos/fixture-a.png').status_code, 404)

    def test_otro_docente_alumno_y_farmacia_denegados(self):
        farmacia = usuario('farmacia', 'MANAGER', area_docente='FARMACIA')
        for actor in [self.otro, self.alumno, farmacia]:
            self.client.force_login(actor)
            for method in [self.client.get, self.client.post]:
                self.assertIn(method(self.url).status_code, [403, 404])
        self.assertEqual(CasoMultimedia.objects.count(), 2)

    def test_administrador_y_paciente(self):
        p = Paciente.objects.create(rut='6.789.124-4', nombre_completo='Fixture', edad=82,
                                    fecha_nacimiento=date(1944,1,1), sexo='M', creado_por=self.docente)
        a = PacienteMultimedia.objects.create(paciente=p, archivo='clinitens/pacientes/test.png')
        self.client.force_login(self.admin)
        url = reverse('clinitensdocente:paciente_adjunto_retirar', args=[a.pk])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.post(url).status_code, 302)
        self.assertTrue(Paciente.objects.filter(pk=p.pk).exists())
        self.assertFalse(PacienteMultimedia.objects.exists())

    def test_anonimo_y_csrf(self):
        self.assertEqual(self.client.post(self.url).status_code, 302)
        c = Client(enforce_csrf_checks=True)
        c.force_login(self.docente)
        self.assertEqual(c.post(self.url).status_code, 403)
        self.assertTrue(CasoMultimedia.objects.filter(pk=self.uno.pk).exists())
