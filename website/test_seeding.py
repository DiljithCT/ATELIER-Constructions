from io import StringIO
from django.core.management import call_command
from django.test import TestCase
from .models import Project


class SeedTests(TestCase):
    def test_seed_preserves_edits_and_existing_projects(self):
        existing = Project.objects.create(title='Owner project')
        call_command('seed_projects', stdout=StringIO())
        self.assertEqual(Project.objects.count(), 5)
        concept = Project.objects.get(seed_key='courtyard-house')
        concept.title = 'Edited title'
        concept.published = False
        concept.save()
        call_command('seed_projects', stdout=StringIO())
        concept.refresh_from_db()
        self.assertEqual(Project.objects.count(), 5)
        self.assertEqual(concept.title, 'Edited title')
        self.assertFalse(concept.published)
        self.assertTrue(Project.objects.filter(pk=existing.pk).exists())

    def test_database_content_on_public_pages(self):
        call_command('seed_projects', stdout=StringIO())
        project = Project.objects.get(seed_key='courtyard-house')
        project.title = 'Updated concept'
        project.save()
        for url in ('/', '/projects/', project.get_absolute_url()):
            self.assertContains(self.client.get(url), 'Updated concept')
        self.assertRedirects(self.client.get('/project-detail/?concept=courtyard-house'), project.get_absolute_url())
        project.published = False
        project.save()
        self.assertNotContains(self.client.get('/'), 'Updated concept')
        self.assertEqual(self.client.get('/project-detail/?concept=courtyard-house').status_code, 404)

