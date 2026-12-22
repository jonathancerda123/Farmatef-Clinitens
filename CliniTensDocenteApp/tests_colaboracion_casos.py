from django.test import TestCase
from django.urls import reverse
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import SimpleUploadedFile
from core.test_helpers import usuario
from core.permissions import objetos_del_docente
from .models import CasoClinico, CasoMultimedia, Curso, CodigoActividad
from CliniTensFichaApp.models import FichaClinica
from .views import fichas_visibles_para
from UsuarioApp.forms import AreaDocenteForm


class ColaboracionCasosTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin=usuario('admin065',None,is_superuser=True,is_staff=True)
        cls.admin2=usuario('adminCargo065','ADMIN')
        cls.a=usuario('docenteA065','MANAGER','ENFERMERIA')
        cls.b=usuario('docenteB065','MANAGER','AMBOS')
        cls.other=usuario('ajeno065','MANAGER','ENFERMERIA')
        cls.pharma=usuario('farmacia065','MANAGER','FARMACIA')
        cls.inactive=usuario('inactivo065','MANAGER','ENFERMERIA',is_active=False)
        cls.student=usuario('alumno065')
        cls.case=CasoClinico.objects.create(titulo='Caso compartido',contenido='<p>Inicial</p>',creado_por=cls.admin)
        cls.course_a=Curso.objects.create(nombre='Sección A 065',carrera='ENFERMERIA',creado_por=cls.a)
        cls.course_b=Curso.objects.create(nombre='Sección B 065',carrera='ENFERMERIA',creado_por=cls.b)

    def configure(self, collaborators=None, version=1, principal=None):
        self.client.force_login(self.admin)
        return self.client.post(reverse('clinitensdocente:caso_responsable',args=[self.case.pk]),{
            'responsable':principal or self.admin.pk,'docentes_colaboradores':collaborators if collaborators is not None else [self.a.pk,self.b.pk], 'asignacion_version':version})

    def test_administrative_form_get_is_read_only(self):
        self.client.force_login(self.admin)
        response=self.client.get(reverse('clinitensdocente:caso_responsable',args=[self.case.pk]))
        self.assertContains(response,'Responsable principal (administrador)')
        self.assertContains(response,'Docentes colaboradores')
        self.assertContains(response,self.a.username)
        self.assertNotContains(response,self.pharma.username)
        self.case.refresh_from_db();self.assertIsNone(self.case.responsable_id)
        self.assertFalse(self.case.docentes_colaboradores.exists())

    def test_assign_two_without_duplicating_case_or_author(self):
        self.assertEqual(self.configure().status_code,302)
        self.case.refresh_from_db()
        self.assertEqual(self.case.responsable_id,self.admin.pk)
        self.assertEqual(self.case.creado_por_id,self.admin.pk)
        self.assertEqual(set(self.case.docentes_colaboradores.values_list('pk',flat=True)),{self.a.pk,self.b.pk})
        self.assertEqual(CasoClinico.objects.count(),1)
        self.assertEqual(self.case.asignacion_version,2)

    def test_rejects_nonadmin_principal_and_incompatible_collaborators_atomically(self):
        for principal,collaborators in [(self.a.pk,[self.b.pk]),(self.admin.pk,[self.pharma.pk]),(self.admin.pk,[self.inactive.pk]),(self.admin.pk,[self.admin2.pk])]:
            self.assertEqual(self.configure(principal=principal,collaborators=collaborators).status_code,200)
            self.case.refresh_from_db();self.assertIsNone(self.case.responsable_id)
            self.assertFalse(self.case.docentes_colaboradores.exists())
            self.assertEqual(self.case.asignacion_version,1)
        self.assertEqual(self.configure(principal=self.admin2.pk).status_code,302)

    def test_only_administration_can_assign_even_a_collaborator(self):
        self.configure()
        url=reverse('clinitensdocente:caso_responsable',args=[self.case.pk])
        for actor in (self.a,self.b,self.other,self.student,self.pharma):
            self.client.force_login(actor)
            self.assertEqual(self.client.get(url).status_code,403)
            self.assertEqual(self.client.post(url,{'responsable':self.admin.pk,'asignacion_version':2}).status_code,403)
        self.client.logout();self.assertEqual(self.client.get(url).status_code,302)

    def test_two_collaborators_can_preview_edit_and_open_private_media(self):
        self.configure()
        attachment=CasoMultimedia.objects.create(caso=self.case,archivo=ContentFile(b'%PDF-1.4\n%%EOF',name='shared065.pdf'))
        for actor in (self.a,self.b):
            self.client.force_login(actor)
            self.assertEqual(self.client.get(reverse('clinitensdocente:caso_previsualizar',args=[self.case.pk])).status_code,200)
            response=self.client.get(reverse('clinitensdocente:caso_editar',args=[self.case.pk]))
            self.assertContains(response,'name="contenido_version"')
            media=self.client.get(attachment.archivo.url);self.assertEqual(media.status_code,200);media.close()
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(attachment.archivo.url).status_code,404)
        self.assertEqual(self.client.get(reverse('clinitensdocente:caso_editar',args=[self.case.pk])).status_code,404)

    def test_shared_edit_cas_does_not_overwrite_or_append_stale_attachment(self):
        self.configure()
        url=reverse('clinitensdocente:caso_editar',args=[self.case.pk])
        self.client.force_login(self.a)
        first=self.client.post(url,{'titulo':'Edición A','contenido':'<p>Guardado A</p>','contenido_version':1})
        self.assertEqual(first.status_code,302)
        self.client.force_login(self.b)
        stale=self.client.post(url,{'titulo':'Edición B obsoleta','contenido':'<p>Texto B</p>','contenido_version':1,'archivos':SimpleUploadedFile('obsoleto.pdf',b'%PDF-1.4\n%%EOF',content_type='application/pdf')})
        self.assertEqual(stale.status_code,409)
        self.assertContains(stale,'otra pestaña',status_code=409)
        self.case.refresh_from_db();self.assertEqual(self.case.titulo,'Edición A')
        self.assertEqual(self.case.contenido_version,2)
        self.assertFalse(self.case.archivos.exists())
        self.assertEqual(self.case.responsable_id,self.admin.pk)
        self.assertEqual(self.case.docentes_colaboradores.count(),2)

    def test_edit_cannot_inject_assignments_or_change_author(self):
        self.configure();self.client.force_login(self.a)
        response=self.client.post(reverse('clinitensdocente:caso_editar',args=[self.case.pk]),{
            'titulo':'Contenido autorizado','contenido':'<p>Texto</p>','contenido_version':1,
            'responsable':self.a.pk,'creado_por':self.a.pk,'docentes_colaboradores':[self.other.pk]})
        self.assertEqual(response.status_code,302)
        self.case.refresh_from_db();self.assertEqual(self.case.responsable_id,self.admin.pk)
        self.assertEqual(self.case.creado_por_id,self.admin.pk)
        self.assertFalse(self.case.docentes_colaboradores.filter(pk=self.other.pk).exists())

    def test_missing_edit_version_never_writes(self):
        self.configure();self.client.force_login(self.a)
        response=self.client.post(reverse('clinitensdocente:caso_editar',args=[self.case.pk]),{'titulo':'Sin versión','contenido':'<p>Texto</p>'})
        self.assertEqual(response.status_code,200)
        self.assertIn('contenido_version',response.context['form'].errors)
        self.case.refresh_from_db();self.assertEqual(self.case.titulo,'Caso compartido')

    def test_each_teacher_uses_same_case_in_own_section(self):
        self.configure()
        for actor,course,code in [(self.a,self.course_a,'ACT065A'),(self.b,self.course_b,'ACT065B')]:
            self.client.force_login(actor)
            response=self.client.post(reverse('clinitensdocente:codigos'),{'codigo':code,'caso_clinico':self.case.pk,'curso':course.pk})
            self.assertEqual(response.status_code,302)
            activity=CodigoActividad.objects.get(codigo=code)
            self.assertEqual(activity.caso_clinico_id,self.case.pk)
            self.assertEqual(activity.creado_por_id,actor.pk)
        self.assertEqual(CasoClinico.objects.count(),1)
        self.client.force_login(self.a)
        response=self.client.get(reverse('clinitensdocente:codigos'))
        self.assertEqual(list(response.context['codigos'].values_list('codigo',flat=True)),['ACT065A'])
        ajeno=CodigoActividad.objects.get(codigo='ACT065B')
        self.assertEqual(self.client.post(reverse('clinitensdocente:codigo_cambiar_estado',args=[ajeno.pk])).status_code,404)

    def test_collaboration_does_not_grant_another_section(self):
        self.configure();self.client.force_login(self.a)
        response=self.client.post(reverse('clinitensdocente:codigos'),{'codigo':'DEN065','caso_clinico':self.case.pk,'curso':self.course_b.pk})
        self.assertEqual(response.status_code,200)
        self.assertFalse(CodigoActividad.objects.filter(codigo='DEN065').exists())
        self.assertEqual(self.client.get(reverse('clinitensdocente:curso_detalle',args=[self.course_b.pk])).status_code,404)

    def test_no_course_activity_is_owned_by_teacher_not_catalog_admin(self):
        self.configure();self.client.force_login(self.a)
        self.assertEqual(self.client.post(reverse('clinitensdocente:codigos'),{'codigo':'LIBRE065','caso_clinico':self.case.pk}).status_code,302)
        self.assertEqual(CodigoActividad.objects.get(codigo='LIBRE065').creado_por_id,self.a.pk)

    def test_revocation_blocks_catalog_edit_media_and_future_activity_but_preserves_records(self):
        self.configure()
        attachment=CasoMultimedia.objects.create(caso=self.case,archivo=ContentFile(b'%PDF-1.4\n%%EOF',name='revocar065.pdf'))
        code=CodigoActividad.objects.create(codigo='HIST065',caso_clinico=self.case,creado_por=self.a)
        ficha=FichaClinica.objects.create(codigo_actividad=code,docente=self.a,estudiante=self.student)
        self.assertEqual(self.configure(collaborators=[self.b.pk],version=2).status_code,302)
        self.client.force_login(self.a)
        self.assertEqual(self.client.get(reverse('clinitensdocente:caso_editar',args=[self.case.pk])).status_code,404)
        self.assertEqual(self.client.get(attachment.archivo.url).status_code,404)
        response=self.client.post(reverse('clinitensdocente:codigos'),{'codigo':'NUEVO065','caso_clinico':self.case.pk})
        self.assertEqual(response.status_code,200);self.assertFalse(CodigoActividad.objects.filter(codigo='NUEVO065').exists())
        ficha.refresh_from_db();self.assertEqual(ficha.docente_id,self.a.pk)
        self.assertTrue(fichas_visibles_para(self.a).filter(pk=ficha.pk).exists())
        self.assertFalse(fichas_visibles_para(self.b).filter(pk=ficha.pk).exists())
        self.assertEqual(CasoClinico.objects.count(),1);self.assertTrue(CasoMultimedia.objects.filter(pk=attachment.pk).exists())

    def test_collaborator_cannot_delete_entire_case(self):
        self.configure();self.client.force_login(self.a)
        self.assertEqual(self.client.post(reverse('clinitensdocente:caso_eliminar',args=[self.case.pk])).status_code,404)
        self.assertTrue(CasoClinico.objects.filter(pk=self.case.pk).exists())
        self.assertNotContains(self.client.get(reverse('clinitensdocente:casos')),'title="Eliminar caso"')

    def test_stale_assignment_does_not_replace_collaborators(self):
        self.configure()
        self.assertEqual(self.configure(collaborators=[self.other.pk],version=1).status_code,409)
        self.assertEqual(set(self.case.docentes_colaboradores.values_list('pk',flat=True)),{self.a.pk,self.b.pk})

    def test_area_change_cannot_leave_incompatible_collaboration(self):
        self.configure()
        form=AreaDocenteForm({'area_docente':'FARMACIA'},instance=self.a.profile)
        self.assertFalse(form.is_valid())
        self.a.profile.refresh_from_db();self.assertEqual(self.a.profile.area_docente,'ENFERMERIA')

    def test_inactive_collaborator_is_denied_and_no_duplicates_from_m2m(self):
        self.configure()
        self.assertEqual(objetos_del_docente(CasoClinico.objects.all(),self.a).count(),1)
        self.a.is_active=False;self.a.save(update_fields=['is_active'])
        self.assertFalse(objetos_del_docente(CasoClinico.objects.all(),self.a).exists())

    def test_collaborator_adds_attachment_to_same_case(self):
        self.configure();self.client.force_login(self.a)
        response=self.client.post(reverse('clinitensdocente:caso_editar',args=[self.case.pk]),{
            'titulo':'Caso con adjunto','contenido':'<p>Texto actualizado</p>','contenido_version':1,
            'archivos':SimpleUploadedFile('colaborador.pdf',b'%PDF-1.4\n%%EOF',content_type='application/pdf')})
        self.assertEqual(response.status_code,302)
        self.assertEqual(self.case.archivos.count(),1)
        self.assertEqual(CasoClinico.objects.count(),1)
        self.client.force_login(self.b)
        attachment=self.case.archivos.get()
        response=self.client.get(attachment.archivo.url)
        self.assertEqual(response.status_code,200);response.close()

    def test_technical_admin_does_not_bypass_shared_edit_version(self):
        self.configure()
        self.client.force_login(self.admin)
        response=self.client.post(reverse('admin:CliniTensDocenteApp_casoclinico_change',args=[self.case.pk]),{
            'titulo':'Sin control de versión','contenido':'Otro texto','creado_por':self.admin.pk})
        self.assertEqual(response.status_code,403)
        self.case.refresh_from_db();self.assertEqual(self.case.titulo,'Caso compartido')
