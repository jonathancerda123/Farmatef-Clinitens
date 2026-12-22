from django.test import TestCase

from django.urls import reverse
from django.utils import timezone
from core.test_helpers import usuario as _usuario
from functools import partial
usuario = partial(_usuario, carrera="ENFERMERIA")


class PrivacidadInicioTests(TestCase):
    def test_retorno_uniforme_en_entradas_clinicas(self):
        portada = reverse("clinitens")
        enlace = f'<a class="btn-primary" href="{portada}">← Volver al área clínica</a>'
        vistas_alumno = (
            "clinitensficha:ingreso",
            "clinitens_simulacion:dau_inicio",
            "clinitens_simulacion:enfermeria_inicio",
        )
        vista_docente = "clinitensdocente:estudiantes"
        perfiles = (
            ("RESTRICTED", vistas_alumno, (vista_docente,)),
            ("MANAGER", (vista_docente,), vistas_alumno[1:]),
            ("ADMIN", (vista_docente,), vistas_alumno[1:]),
        )
        for rol, permitidas, denegadas in perfiles:
            with self.subTest(rol=rol):
                self.client.force_login(usuario(f"retorno-{rol.lower()}", rol))
                for vista in permitidas:
                    respuesta = self.client.get(reverse(vista))
                    self.assertContains(respuesta, enlace, count=1, html=True)
                    self.assertTemplateUsed(respuesta, "components/design/volver_area_clinica.html")
                    self.assertContains(respuesta, "Volver al área clínica", count=1)
                self.assertEqual(self.client.get(portada).status_code, 200)
                for vista in denegadas:
                    self.assertEqual(self.client.get(reverse(vista)).status_code, 403)

    def test_estudiante_solo_ve_su_conexion(self):
        student = usuario("alumno")
        other = usuario("ajeno")
        for user in [student, other]:
            user.last_login = timezone.now()
            user.save()
        self.client.force_login(student)
        response = self.client.get(reverse("Home"))
        self.assertNotContains(response, "ajeno@example.test")
        self.assertEqual(list(response.context["object_list"]), [student])

    def test_tarjeta_ficha_clinica_lleva_a_la_vista_de_cada_perfil(self):
        destinos = (
            ("RESTRICTED", "clinitensficha:ingreso", "Abrir ficha clínica"),
            ("MANAGER", "clinitensdocente:estudiantes", "Revisar fichas de estudiantes"),
            ("ADMIN", "clinitensdocente:estudiantes", "Revisar fichas de estudiantes"),
        )
        for cargo, vista, accion in destinos:
            with self.subTest(cargo=cargo):
                self.client.force_login(usuario(cargo.lower(), cargo))
                response = self.client.get(reverse("clinitens"))
                self.assertContains(response, f'href="{reverse(vista)}"')
                self.assertContains(response, accion)
                destino = self.client.get(reverse(vista))
                self.assertEqual(destino.status_code, 200)
                if cargo != "RESTRICTED":
                    self.assertContains(destino, f'href="{reverse("clinitensdocente:en_vivo")}"')

    def test_acceso_principal_clinico_abre_los_casos_del_perfil(self):
        portada = reverse("clinitens")
        casos_estudiante = reverse("clinitens_simulacion:estudiante_casos")
        casos_docente = reverse("clinitens_simulacion:docente_casos")
        for rol in ("RESTRICTED", "MANAGER", "ADMIN"):
            with self.subTest(rol=rol):
                self.client.force_login(usuario(f"casos-{rol.lower()}", rol))
                vista = self.client.get(portada)
                if rol == "RESTRICTED":
                    self.assertContains(vista, f'href="{casos_estudiante}"')
                    self.assertContains(vista, "Mis casos de práctica")
                    self.assertEqual(self.client.get(casos_estudiante).status_code, 200)
                    self.assertEqual(self.client.get(casos_docente).status_code, 403)
                else:
                    self.assertContains(vista, f'href="{casos_docente}#casos-titulo"')
                    self.assertEqual(self.client.get(casos_docente).status_code, 200)
                    self.assertEqual(self.client.get(casos_estudiante).status_code, 403)
        self.client.force_login(usuario("casos-sin-perfil", None))
        vista = self.client.get(portada)
        self.assertNotContains(vista, "Mis casos de práctica")
        self.assertNotContains(vista, "Gestionar casos de simulación")
