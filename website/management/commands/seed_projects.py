import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from website.models import Project


class Command(BaseCommand):
    help = 'Create missing concept projects without overwriting admin edits.'

    @transaction.atomic
    def handle(self, *args, **options):
        path = Path(__file__).resolve().parents[2] / 'seeds' / 'projects.json'
        records = json.loads(path.read_text(encoding='utf8'))
        created = 0
        for record in records:
            key = record.pop('seed_key')
            _, added = Project.objects.get_or_create(seed_key=key, defaults=record)
            created += added
        self.stdout.write(f'Created {created} concept projects.')

