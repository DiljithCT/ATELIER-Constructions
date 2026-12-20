from django.contrib.staticfiles.management.commands.runserver import Command as Runserver
from django.core.management import call_command


class Command(Runserver):
    def inner_run(self, *args, **options):
        call_command('migrate', interactive=False, verbosity=0)
        call_command('seed_projects', verbosity=0)
        call_command('seed_enquiries', verbosity=0)
        call_command('seed_quote_requests', verbosity=0)
        return super().inner_run(*args, **options)

