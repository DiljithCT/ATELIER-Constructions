from io import StringIO

from django.core.management import call_command
from django.test import TestCase

from .models import ContactEnquiry


class EnquirySeedTests(TestCase):
    def test_repeat_seed_preserves_records_and_review_status(self):
        owner = ContactEnquiry.objects.create(
            name='Existing visitor', email='visitor@example.com',
            subject='Existing enquiry', message='Keep this record.',
        )
        call_command('seed_enquiries', stdout=StringIO())
        self.assertEqual(ContactEnquiry.objects.count(), 5)
        sample = ContactEnquiry.objects.get(seed_key='sample-home-build')
        sample.reviewed = True
        sample.message = 'Updated sample'
        sample.save()
        call_command('seed_enquiries', stdout=StringIO())
        sample.refresh_from_db()
        self.assertEqual(ContactEnquiry.objects.count(), 5)
        self.assertTrue(sample.reviewed)
        self.assertEqual(sample.message, 'Updated sample')
        self.assertTrue(ContactEnquiry.objects.filter(pk=owner.pk).exists())
        for enquiry in ContactEnquiry.objects.filter(seed_key__isnull=False):
            enquiry.full_clean()
            self.assertTrue(enquiry.subject.startswith('[Sample]'))
            self.assertTrue(enquiry.email.endswith('@example.com'))

