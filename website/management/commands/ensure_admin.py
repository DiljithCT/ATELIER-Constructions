import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Create the initial Django superuser if it does not already exist.'

    def handle(self, *args, **options):
        username = os.getenv('ADMIN_USERNAME', '').strip()
        password = os.getenv('ADMIN_INITIAL_PASSWORD', '')
        email = os.getenv('ADMIN_EMAIL', '').strip()

        if not username or not password:
            raise CommandError('ADMIN_USERNAME and ADMIN_INITIAL_PASSWORD must be set.')

        User = get_user_model()
        username_field = User.USERNAME_FIELD
        lookup = {username_field: username}
        user = User._default_manager.filter(**lookup).first()

        if user:
            if not user.is_superuser:
                raise CommandError('The configured admin account exists but is not a superuser.')
            self.stdout.write('The initial superuser already exists; its password was not changed.')
            return

        try:
            validate_password(password)
        except ValidationError as error:
            raise CommandError('; '.join(error.messages)) from error

        user_fields = {
            username_field: username,
            User.get_email_field_name(): email,
            'password': password,
        }
        User._default_manager.create_superuser(**user_fields)
        self.stdout.write(self.style.SUCCESS('Created the initial superuser.'))
