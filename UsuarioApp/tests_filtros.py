from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from core.test_helpers import usuario

class UserFilterTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = usuario('root', cargo=None, is_superuser=True, is_staff=True)
        cls.student = usuario('estudiante')
        cls.teacher = usuario('farmacia', 'MANAGER', 'FARMACIA')
        cls.nurse = usuario('enfermeria', 'MANAGER', 'ENFERMERIA')
        cls.both = usuario('ambos', 'MANAGER', 'AMBOS')
        cls.position_admin = usuario('administrador', 'ADMIN')

    def setUp(self):
        self.client.force_login(self.admin)
        self.url = reverse('User')

    def ids(self, **query):
        response = self.client.get(self.url, query)
        self.assertEqual(response.status_code, 200)
        return {u.pk for u in response.context['users']}

    def test_roles_and_superuser_without_profile(self):
        self.assertEqual(self.ids(perfil='ADMIN'), {self.admin.pk, self.position_admin.pk})
        self.assertEqual(self.ids(perfil='RESTRICTED'), {self.student.pk})
        self.assertEqual(self.ids(perfil='MANAGER'), {self.teacher.pk, self.nurse.pk, self.both.pk})

    def test_areas_and_combined_email_search(self):
        self.assertEqual(self.ids(area='FARMACIA'), {self.teacher.pk, self.both.pk})
        self.assertEqual(self.ids(area='ENFERMERIA'), {self.nurse.pk, self.both.pk})
        self.assertEqual(self.ids(area='AMBOS'), {self.both.pk})
        self.assertEqual(self.ids(search='  farmacia@example.test  ', perfil='MANAGER', area='FARMACIA'), {self.teacher.pk})

    def test_irrelevant_area_is_ignored_by_server(self):
        self.assertEqual(self.ids(perfil='RESTRICTED', area='FARMACIA'), {self.student.pk})
        self.assertEqual(self.ids(perfil='ADMIN', area='invalid'), {self.admin.pk, self.position_admin.pk})

    def test_invalid_filters_are_rejected(self):
        for query in [{'perfil':'invalid'}, {'area':'invalid'}, {'search':'a'*151}]:
            response = self.client.get(self.url, query)
            self.assertFalse(response.context['filter_form'].is_valid())
            self.assertEqual(list(response.context['users']), [])

    def test_pagination_and_state_preserve_filters(self):
        User.objects.bulk_create([User(username=f'inactive{i}', first_name='Grupo &', is_active=False) for i in range(12)])
        response = self.client.get(self.url, {'inactive':'1', 'search':'Grupo &'})
        self.assertEqual(response.context['paginator'].count, 12)
        self.assertEqual(len(response.context['users']), 9)
        self.assertIn('search=Grupo+%26', response.context['pagination_query'])
        self.assertIn('inactive=1', response.context['pagination_query'])
        self.assertNotIn('inactive', response.context['toggle_query'])
        self.assertEqual(response.context['clear_query'], '?inactive=1')
        response = self.client.get(self.url, {'inactive':'1', 'search':'Grupo &', 'page':2})
        self.assertEqual(len(response.context['users']), 3)

    def test_direct_access_remains_admin_only(self):
        for user in (self.student, self.teacher):
            self.client.force_login(user)
            self.assertEqual(self.client.get(self.url, {'perfil':'ADMIN'}).status_code, 403)
        self.client.logout()
        self.assertEqual(self.client.get(self.url).status_code, 302)
