from io import StringIO

from django.core.management import call_command
from django.test import TestCase

from .models import QuoteRequest


class QuoteRequestSeedCommandTests(TestCase):
    def test_seed_is_idempotent(self):
        first_output = StringIO()
        second_output = StringIO()

        call_command('seed_quote_requests', stdout=first_output)
        call_command('seed_quote_requests', stdout=second_output)

        self.assertEqual(QuoteRequest.objects.count(), 3)
        self.assertIn('Created 3 sample quote requests.', first_output.getvalue())
        self.assertIn('Created 0 sample quote requests.', second_output.getvalue())
        self.assertTrue(QuoteRequest.objects.filter(email='residential@example.com').exists())
