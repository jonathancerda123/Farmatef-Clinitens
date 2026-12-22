from django.test import TestCase
from django.urls import reverse
from core.test_helpers import usuario
from core.permissions import es_estudiante_de_area
from UsuarioApp.models import Profile


class AccesoCarreraTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.enf = usuario("enf067", carrera="ENFERMERIA")
        cls.far = usuario("far067", carrera="FARMACIA")
        cls.vacio = usuario("vacio067")

    def test_inicio_y_menu_solo_carrera(self):
        for user,si,no in [(self.enf,"clinitens","farmatef:practica_recetas"),(self.far,"farmatef:practica_recetas","clinitens")]:
            self.client.force_login(user)
            response=self.client.get(reverse("Home"))
            self.assertContains(response, 'href="'+reverse(si)+'"')
            self.assertNotContains(response, 'href="'+reverse(no)+'"')

    def test_enfermeria_no_entra_farmacia_get_post_ni_sala(self):
        self.client.force_login(self.enf)
        for name in ["farmatef","farmatef:practica_recetas","farmatef:sala","farmatef:inventario","farmatef:mis_etiquetas"]:
            for method in [self.client.get,self.client.post]:
                self.assertEqual(method(reverse(name)).status_code,403,name)
        self.assertEqual(self.client.get(reverse("clinitens")).status_code,200)

    def test_farmacia_no_entra_clinica_get_post(self):
        self.client.force_login(self.far)
        for name in ["clinitens","clinitensficha:ingreso","clinitens_simulacion:estudiante_casos","clinitens_simulacion:dau_inicio","clinitens_simulacion:enfermeria_inicio"]:
            for method in [self.client.get,self.client.post]:
                self.assertEqual(method(reverse(name)).status_code,403,name)
        self.assertEqual(self.client.get(reverse("farmatef:practica_recetas")).status_code,200)

    def test_sin_carrera_no_infiere_ni_modifica_datos(self):
        self.client.force_login(self.vacio)
        r=self.client.get(reverse("Home"))
        self.assertContains(r,"revise la carrera de tu sección")
        for name in ["clinitens","farmatef:practica_recetas"]:
            self.assertEqual(self.client.get(reverse(name)).status_code,403)
        self.vacio.profile.refresh_from_db()
        self.assertEqual(self.vacio.profile.carrera,"")
        self.assertFalse(es_estudiante_de_area(self.vacio,""))

    def test_cambio_de_carrera_se_aplica_sin_reiniciar_sesion(self):
        self.client.force_login(self.enf)
        self.assertEqual(self.client.get(reverse("clinitens")).status_code,200)
        Profile.objects.filter(user_FK=self.enf).update(carrera="FARMACIA")
        self.assertEqual(self.client.get(reverse("clinitens")).status_code,403)
        self.assertEqual(self.client.get(reverse("farmatef:practica_recetas")).status_code,200)

    def test_administrador_global_y_docente_se_conservan(self):
        for user in [usuario("root067",None,is_superuser=True),usuario("admin067","ADMIN")]:
            self.client.force_login(user)
            for name in ["clinitens","farmatef"]:
                self.assertEqual(self.client.get(reverse(name)).status_code,200)
        user=usuario("doc067","MANAGER",area_docente="ENFERMERIA")
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse("farmatef")).status_code,403)

    def test_adjunto_clinico_ya_vinculado_rechaza_carrera_farmacia(self):
        from django.core.files.base import ContentFile
        from CliniTensDocenteApp.models import CasoClinico,CasoMultimedia,CodigoActividad
        from CliniTensFichaApp.models import FichaClinica
        teacher=usuario("medios067","MANAGER")
        case=CasoClinico.objects.create(titulo="Simulado",contenido="Texto",creado_por=teacher)
        media=CasoMultimedia.objects.create(caso=case,archivo=ContentFile(b"%PDF-1.4 simulado",name="ficticio.pdf"))
        code=CodigoActividad.objects.create(codigo="MEDIA067",caso_clinico=case,creado_por=teacher,activo=True)
        FichaClinica.objects.create(codigo_actividad=code,docente=teacher,estudiante=self.enf)
        url=reverse("archivo_privado",args=[media.archivo.name])
        self.client.force_login(self.enf)
        r=self.client.get(url);self.assertEqual(r.status_code,200);r.close()
        Profile.objects.filter(user_FK=self.enf).update(carrera="FARMACIA")
        self.assertEqual(self.client.get(url).status_code,404)
