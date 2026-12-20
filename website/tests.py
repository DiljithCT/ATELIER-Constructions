from django.contrib.auth import get_user_model
from django.test import Client, TestCase

from .models import ContactEnquiry, Project, QuoteRequest


class WebsiteTests(TestCase):
    def test_pages(self):
        for path in ('/', '/about/', '/services/', '/projects/', '/project-detail/',
                     '/contact/', '/request-a-quote/'):
            self.assertContains(self.client.get(path, follow=True), '<h1', count=1)

    def test_submissions(self):
        common = dict(name='Sample', email='test@example.com')
        for path, model, fields in [
            ('/contact/', ContactEnquiry, dict(subject='Question', message='Hello')),
            ('/request-a-quote/', QuoteRequest, dict(phone='+91 1234567890',
             project_type='other', project_location='Town', project_description='Plan')),
        ]:
            data = common | fields
            self.assertEqual(Client(enforce_csrf_checks=True).post(path, data).status_code, 403)
            for invalid in [dict(name=' '), dict(email='bad'), dict(phone='.......')]:
                response = self.client.post(path, data | invalid)
                self.assertContains(response, 'aria-invalid="true"')
                self.assertContains(response, 'Sample' if 'name' not in invalid else common['email'])
            self.assertFalse(model.objects.exists())
            response = self.client.post(path, data, follow=True)
            self.assertContains(response, 'received')
            self.client.get(path)
            self.assertEqual(model.objects.get().email, common['email'])

    def test_quote_validation(self):
        for field, value in [('project_type', 'fake'), ('estimated_budget', 'fake'),
                             ('expected_start_date', '2000-01-01'), ('phone', '')]:
            response = self.client.post('/request-a-quote/', {field: value})
            self.assertIn(field, response.context['form'].errors)

    def test_publish(self):
        project = Project.objects.create(title='Sample Villa', description='Study')
        url = project.get_absolute_url()
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertNotContains(self.client.get('/projects/'), project.title)
        project.published = True
        project.save()
        self.assertContains(self.client.get('/projects/'), url)
        self.assertContains(self.client.get(url), project.title)

    def test_admin(self):
        self.client.force_login(get_user_model().objects.create_superuser(username='tester'))
        for model in (Project, ContactEnquiry, QuoteRequest):
            url = '/admin/website/' + model._meta.model_name + '/'
            self.assertEqual(self.client.get(url).status_code, 200)
