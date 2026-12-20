from django.test import TestCase
from .models import ContactEnquiry


class EnquiryModalTests(TestCase):
    def test_json_validation_and_save(self):
        response = self.client.post('/contact/', {}, HTTP_ACCEPT='application/json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('email', response.json()['errors'])
        self.assertFalse(ContactEnquiry.objects.exists())
        response = self.client.post('/contact/', {
            'name': 'Sample', 'email': 'sample@example.com',
            'subject': 'Enquiry', 'message': 'Sample message',
        }, HTTP_ACCEPT='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('received', response.json()['message'])
        self.assertEqual(ContactEnquiry.objects.count(), 1)
