from django.test import TestCase, Client
from django.core.management import call_command
from .models import Inquiry, SiteSettings, Service

class WebsiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_content')

    def test_page_and_visibility(self):
        service = Service.objects.first()
        service.active = False
        service.save()
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'eloyarjona_golf')
        self.assertNotContains(response, '<h3>' + service.title + '</h3>')

    def test_contact_requires_privacy_configuration(self):
        self.client.post('/', {'name': 'Test', 'email': 'test@example.com', 'message': 'Una clase', 'consent': True})
        self.assertEqual(Inquiry.objects.count(), 0)

    def test_contact_validation_and_success(self):
        site = SiteSettings.objects.first()
        site.privacy = 'Información de privacidad de prueba'
        site.save()
        data = {'name': 'Test', 'email': 'test@example.com', 'message': 'Una clase'}
        self.client.post('/', data)
        self.assertEqual(Inquiry.objects.count(), 0)
        data['consent'] = True
        response = self.client.post('/', data)
        self.assertRedirects(response, '/#contacto')
        self.assertEqual(Inquiry.objects.count(), 1)
        data['website'] = 'spam'
        self.client.post('/', data)
        self.assertEqual(Inquiry.objects.count(), 1)

    def test_csrf_and_admin_protected(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post('/', {}).status_code, 403)
        self.assertEqual(self.client.get('/admin/website/inquiry/').status_code, 302)

    def test_seed_preserves_changes(self):
        site = SiteSettings.objects.first()
        site.headline = 'Texto editado'
        site.save()
        call_command('seed_content')
        site.refresh_from_db()
        self.assertEqual(site.headline, 'Texto editado')
        self.assertEqual(Service.objects.count(), 5)
