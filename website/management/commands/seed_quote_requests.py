import json
from datetime import date
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from website.models import QuoteRequest


class Command(BaseCommand):
    help = 'Create sample quote requests without overwriting existing records.'

    @transaction.atomic
    def handle(self, *args, **options):
        path = Path(__file__).resolve().parents[2] / 'seeds' / 'quote_requests.json'
        records = json.loads(path.read_text(encoding='utf8'))
        created = 0
        for record in records:
            values = record.copy()
            if values.get('expected_start_date'):
                values['expected_start_date'] = date.fromisoformat(values['expected_start_date'])
            lookup = {
                'email': values['email'],
                'project_location': values['project_location'],
                'project_description': values['project_description'],
            }
            if QuoteRequest.objects.filter(**lookup).exists():
                continue
            enquiry = QuoteRequest(**values)
            enquiry.full_clean()
            enquiry.save()
            created += 1
        self.stdout.write(f'Created {created} sample quote requests.')
