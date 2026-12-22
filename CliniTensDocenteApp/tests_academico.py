from django.test import TestCase
from django.urls import reverse
from django.core.exceptions import ValidationError
from django.db import transaction
from core.test_helpers import usuario
from core.permissions import objetos_del_docente
from UsuarioApp.models import Profile
from UsuarioApp.forms import AreaDocenteForm
from .models import Curso, CasoClinico, CodigoActividad
from .forms import CursoForm, CodigoActividadForm
from .academico import configurar_curso
from .students import importar


class CarrerasResponsablesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = usuario('admin064', cargo=None, is_superuser=True, is_staff=True)
        cls.nurse = usuario('sandro064', 'MANAGER', 'ENFERMERIA')
        cls.pharma = usuario('farmacia064', 'MANAGER', 'FARMACIA')
        cls.other = usuario('otro064', 'MANAGER', 'ENFERMERIA')
        cls.student = usuario('alumno064')
        cls.enf = Curso.objects.create(nombre='Sección Enfermería', carrera='ENFERMERIA', creado_por=cls.admin, responsable=cls.nurse)
        cls.far = Curso.objects.create(nombre='Sección Farmacia', carrera='FARMACIA', creado_por=cls.admin, responsable=cls.pharma)
        cls.case = CasoClinico.objects.create(titulo='Caso 064', contenido='Contexto ficticio', creado_por=cls.admin)

    def test_career_inherited_and_preserved_after_removal(self):
        self.enf.estudiantes.add(self.student)
        self.student.profile.refresh_from_db()
        self.assertEqual(self.student.profile.carrera, 'ENFERMERIA')
        self.enf.estudiantes.remove(self.student)
        with self.assertRaises(ValidationError), transaction.atomic():
            self.far.estudiantes.add(self.student)
        self.assertFalse(self.far.estudiantes.exists())
        self.student.profile.refresh_from_db()
        self.assertEqual(self.student.profile.carrera, 'ENFERMERIA')

    def test_multiple_sections_same_career_and_reverse_add(self):
        other = Curso.objects.create(nombre='Segunda sección', carrera='ENFERMERIA', creado_por=self.nurse)
        self.student.cursos_clinitens.add(self.enf, other)
        self.assertEqual(self.student.cursos_clinitens.count(), 2)
        with self.assertRaises(ValidationError), transaction.atomic():
            self.student.cursos_clinitens.add(self.far)
        self.assertFalse(self.far.estudiantes.exists())

    def test_bulk_add_is_all_or_nothing(self):
        incompatible = usuario('farmaciaAlumno064')
        self.far.estudiantes.add(incompatible)
        with self.assertRaises(ValidationError), transaction.atomic():
            self.enf.estudiantes.add(self.student, incompatible)
        self.student.profile.refresh_from_db()
        self.assertEqual(self.student.profile.carrera, '')
        self.assertFalse(self.enf.estudiantes.exists())

    def test_legacy_requires_explicit_classification(self):
        legacy = Curso.objects.create(nombre='TENS nombre no es clasificación', creado_por=self.admin)
        with self.assertRaises(ValidationError), transaction.atomic():
            legacy.estudiantes.add(self.student)
        configurar_curso(legacy, carrera='ENFERMERIA', responsable=self.nurse, actor=self.admin, version=1)
        legacy.refresh_from_db()
        self.assertEqual(legacy.creado_por, self.admin)
        legacy.estudiantes.add(self.student)
        self.assertTrue(legacy.estudiantes.filter(pk=self.student.pk).exists())

    def test_legacy_conflict_rolls_back_configuration(self):
        legacy = Curso.objects.create(nombre='Heredada conflictiva', creado_por=self.admin)
        self.far.estudiantes.add(self.student)
        # Reproduce an existing legacy relationship, not a new application enrollment.
        Curso.estudiantes.through.objects.create(curso_id=legacy.pk, user_id=self.student.pk)
        with self.assertRaises(ValidationError), transaction.atomic():
            configurar_curso(legacy, carrera='ENFERMERIA', responsable=self.nurse, actor=self.admin, version=1)
        legacy.refresh_from_db()
        self.assertEqual(legacy.carrera, '')
        self.assertIsNone(legacy.responsable_id)

    def test_classification_assigns_all_compatible_legacy_members(self):
        legacy = Curso.objects.create(nombre='Heredada compatible', creado_por=self.admin)
        Curso.estudiantes.through.objects.create(curso_id=legacy.pk, user_id=self.student.pk)
        configurar_curso(legacy, carrera='ENFERMERIA', responsable=self.nurse, actor=self.admin, version=1)
        self.student.profile.refresh_from_db()
        self.assertEqual(self.student.profile.carrera, 'ENFERMERIA')

    def test_teacher_cannot_create_other_career_and_form_requires_career(self):
        self.assertFalse(CursoForm({'nombre':'Sin carrera'}, actor=self.nurse).is_valid())
        self.assertFalse(CursoForm({'nombre':'Otra carrera', 'carrera':'FARMACIA'}, actor=self.nurse).is_valid())
        self.assertTrue(CursoForm({'nombre':'Nueva sección', 'carrera':'ENFERMERIA'}, actor=self.nurse).is_valid())

    def test_admin_configure_route_and_stale_version(self):
        url = reverse('clinitensdocente:curso_configurar', args=[self.enf.pk])
        self.client.force_login(self.admin)
        self.assertContains(self.client.get(url), 'Guardar asignación')
        payload={'carrera':'ENFERMERIA', 'responsable':self.other.pk, 'asignacion_version':1}
        self.assertEqual(self.client.post(url, payload).status_code, 302)
        payload['responsable']=self.nurse.pk
        self.assertContains(self.client.post(url, payload), 'otra pestaña')
        self.enf.refresh_from_db()
        self.assertEqual(self.enf.responsable_id, self.other.pk)
        self.assertEqual(self.enf.creado_por_id, self.admin.pk)

    def test_assignment_only_admin_and_compatible_teacher(self):
        url=reverse('clinitensdocente:caso_responsable',args=[self.case.pk])
        for who in (self.student,self.nurse):
            self.client.force_login(who)
            self.assertEqual(self.client.post(url, {'responsable':self.nurse.pk,'asignacion_version':1}).status_code,403)
        self.client.force_login(self.admin)
        self.assertEqual(self.client.post(url, {'responsable':self.pharma.pk,'asignacion_version':1}).status_code,200)
        self.case.refresh_from_db()
        self.assertIsNone(self.case.responsable_id)
        self.assertEqual(self.client.post(url, {'responsable':self.admin.pk,'asignacion_version':1,'docentes_colaboradores':[self.nurse.pk]}).status_code,302)
        self.case.refresh_from_db()
        self.assertEqual(self.case.creado_por_id,self.admin.pk)
        self.assertEqual(self.case.responsable_id,self.admin.pk)
        self.assertEqual(self.client.post(url, {'responsable':self.admin.pk,'asignacion_version':1,'docentes_colaboradores':[self.other.pk]}).status_code,409)

    def test_assigned_case_media_scope_and_new_activity(self):
        self.case.responsable=self.nurse;self.case.save()
        self.assertTrue(objetos_del_docente(CasoClinico.objects.all(),self.nurse).filter(pk=self.case.pk).exists())
        self.assertFalse(objetos_del_docente(CasoClinico.objects.all(),self.other).filter(pk=self.case.pk).exists())
        form=CodigoActividadForm({'codigo':'COD064','caso_clinico':self.case.pk,'curso':self.enf.pk},actor=self.nurse)
        self.assertTrue(form.is_valid(),form.errors)
        self.client.force_login(self.nurse)
        self.assertEqual(self.client.post(reverse('clinitensdocente:codigos'),form.data).status_code,302)
        self.assertEqual(CodigoActividad.objects.get(codigo='COD064').creado_por_id,self.nurse.pk)
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse('clinitensdocente:caso_editar',args=[self.case.pk])).status_code,404)

    def test_assigned_teacher_manages_section_not_another_teacher(self):
        url=reverse('clinitensdocente:curso_agregar_estudiante',args=[self.enf.pk,self.student.pk])
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url).status_code,404)
        self.client.force_login(self.nurse)
        self.assertEqual(self.client.post(url).status_code,302)
        self.assertTrue(self.enf.estudiantes.filter(pk=self.student.pk).exists())

    def test_excel_rejects_other_career_without_credentials(self):
        self.far.estudiantes.add(self.student)
        rows=[['username','email','first_name','last_name'],[self.student.username,self.student.email,'Alumno','Prueba']]
        result,credentials=importar(rows,self.enf,lambda x:x,lambda:'Clave-ficticia-789')
        self.assertEqual(result['agregados'],0)
        self.assertEqual(len(result['errores']),1)
        self.assertEqual(credentials,[])
        self.assertFalse(self.enf.estudiantes.exists())

    def test_student_filter_by_career_and_no_both(self):
        self.enf.estudiantes.add(self.student)
        self.client.force_login(self.admin)
        response=self.client.get(reverse('User'),{'perfil':'RESTRICTED','area':'ENFERMERIA'})
        self.assertContains(response,self.student.username)
        self.assertEqual(list(response.context['users']),[self.student])
        response=self.client.get(reverse('User'),{'perfil':'RESTRICTED','area':'AMBOS'})
        self.assertFalse(response.context['filter_form'].is_valid())

    def test_assigned_teacher_area_cannot_break_responsibility(self):
        form=AreaDocenteForm({'area_docente':'FARMACIA'},instance=self.nurse.profile)
        self.assertFalse(form.is_valid())
        self.nurse.profile.refresh_from_db()
        self.assertEqual(self.nurse.profile.area_docente,'ENFERMERIA')

    def test_unrelated_teacher_area_not_changed_by_classification(self):
        sandro=usuario('sandroSinAsignar064','MANAGER','FARMACIA')
        configurar_curso(self.enf,carrera='ENFERMERIA',responsable=self.nurse,actor=self.admin,version=1)
        sandro.profile.refresh_from_db()
        self.assertEqual(sandro.profile.area_docente,'FARMACIA')

    def test_legacy_clinical_activities_block_pharmacy_classification(self):
        legacy=Curso.objects.create(nombre="Curso con actividad clínica",creado_por=self.admin)
        CodigoActividad.objects.create(codigo="LEG064",caso_clinico=self.case,curso=legacy,creado_por=self.admin)
        with self.assertRaises(ValidationError):
            configurar_curso(legacy,carrera="FARMACIA",responsable=self.pharma,actor=self.admin,version=1)
        legacy.refresh_from_db()
        self.assertEqual(legacy.carrera,"")

    def test_inactive_legacy_member_is_classified_without_reactivation(self):
        legacy=Curso.objects.create(nombre="Sección con alumno inactivo",creado_por=self.admin)
        self.student.is_active=False;self.student.save(update_fields=["is_active"])
        Curso.estudiantes.through.objects.create(curso_id=legacy.pk,user_id=self.student.pk)
        configurar_curso(legacy,carrera="ENFERMERIA",responsable=self.nurse,actor=self.admin,version=1)
        self.student.profile.refresh_from_db();self.student.refresh_from_db()
        self.assertEqual(self.student.profile.carrera,"ENFERMERIA")
        self.assertFalse(self.student.is_active)

    def test_assignment_preserves_old_evaluation_teacher_and_protects_media(self):
        from .models import CasoMultimedia
        from CliniTensFichaApp.models import FichaClinica
        from django.core.files.base import ContentFile
        from CliniTensDocenteApp.views import fichas_visibles_para
        codigo=CodigoActividad.objects.create(codigo="HIST064",caso_clinico=self.case,creado_por=self.admin,activo=True)
        ficha=FichaClinica.objects.create(codigo_actividad=codigo,docente=self.admin,estudiante=self.student)
        adjunto=CasoMultimedia.objects.create(caso=self.case,archivo=ContentFile(b"ficticio",name="archivo064.pdf"))
        self.case.responsable=self.nurse;self.case.save(update_fields=["responsable"])
        self.assertFalse(fichas_visibles_para(self.nurse).filter(pk=ficha.pk).exists())
        ficha.refresh_from_db();self.assertEqual(ficha.docente_id,self.admin.pk)
        self.client.force_login(self.nurse)
        response=self.client.get(adjunto.archivo.url)
        self.assertEqual(response.status_code,200);response.close()
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(adjunto.archivo.url).status_code,404)
