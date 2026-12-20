from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse


phone_validator = RegexValidator(
    r'\A(?=(?:\D*[0-9]){7})\+?[0-9 ().-]+\Z',
    'Enter at least seven digits, with an optional leading +.',
)


class Submission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed = models.BooleanField(default=False)

    class Meta:
        abstract = True
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class ContactEnquiry(Submission):
    seed_key = models.SlugField(null=True, blank=True, unique=True, editable=False)
    phone = models.CharField(max_length=25, blank=True, validators=[phone_validator])
    subject = models.CharField(max_length=120)
    message = models.TextField(max_length=3000)

    class Meta(Submission.Meta):
        verbose_name_plural = 'Contact enquiries'


class QuoteRequest(Submission):
    phone = models.CharField(max_length=25, validators=[phone_validator])
    project_type = models.CharField(max_length=20, choices={
        'residential': 'Residential', 'commercial': 'Commercial',
        'renovation': 'Renovation', 'other': 'Other',
    })
    project_location = models.CharField(max_length=160)
    estimated_budget = models.CharField(max_length=20, blank=True, choices={
        'under-10-lakh': 'Under INR 10 lakh',
        '10-25-lakh': 'INR 10-25 lakh',
        '25-50-lakh': 'INR 25-50 lakh',
        '50-lakh-1-crore': 'INR 50 lakh-1 crore',
        'above-1-crore': 'Above INR 1 crore',
    })
    expected_start_date = models.DateField(null=True, blank=True)
    project_description = models.TextField(max_length=3000)


class Project(models.Model):
    seed_key = models.SlugField(null=True, blank=True, unique=True, editable=False)
    is_concept = models.BooleanField(default=False)
    scope = models.CharField(max_length=200, blank=True)
    image_url = models.URLField(max_length=500, blank=True)
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=80)
    location = models.CharField(max_length=160, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True)
    image_alt = models.CharField(max_length=250, blank=True)
    published = models.BooleanField(default=False)

    def clean(self):
        from django.core.exceptions import ValidationError
        if (self.image or self.image_url) and not self.image_alt.strip():
            raise ValidationError({'image_alt': 'Describe the project photograph.'})

    @property
    def display_image(self):
        return self.image.url if self.image else self.image_url

    def get_absolute_url(self):
        return reverse('published_project', args=[self.pk])

    def __str__(self):
        return self.title
