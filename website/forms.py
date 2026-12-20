from django import forms
from django.utils import timezone

from .models import ContactEnquiry, QuoteRequest


class CleanSubmissionFormMixin:
    """Normalize text input before Django's field and model validation runs."""

    def clean(self):
        cleaned = super().clean()
        for field_name in self.fields:
            value = cleaned.get(field_name)
            if isinstance(value, str):
                cleaned[field_name] = value.strip()
        return cleaned


class ContactForm(CleanSubmissionFormMixin, forms.ModelForm):
    class Meta:
        model = ContactEnquiry
        fields = ('name', 'email', 'phone', 'subject', 'message')


class QuoteForm(CleanSubmissionFormMixin, forms.ModelForm):
    class Meta:
        model = QuoteRequest
        fields = ('name', 'email', 'phone', 'project_type', 'project_location',
                  'estimated_budget', 'expected_start_date', 'project_description')

    def clean_expected_start_date(self):
        date = self.cleaned_data['expected_start_date']
        if date and date < timezone.localdate():
            raise forms.ValidationError('Choose today or a future date.')
        return date
