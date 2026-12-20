import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from website.models import ContactEnquiry


class Command(BaseCommand):
    help = 'Create sample contact enquiries without overwriting existing records.'

    @transaction.atomic
    def handle(self, *args, **options):
        path = Path(__file__).resolve().parents[2] / 'seeds' / 'enquiries.json'
        records = json.loads(path.read_text(encoding='utf8'))
        created = 0
        for record in records:
            key = record.pop('seed_key')
            if not ContactEnquiry.objects.filter(seed_key=key).exists():
                enquiry = ContactEnquiry(seed_key=key, **record)
                enquiry.full_clean()
                _, added = ContactEnquiry.objects.get_or_create(seed_key=key, defaults=record)
                created += added
        self.stdout.write(f'Created {created} sample enquiries.')

