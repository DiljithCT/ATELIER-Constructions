from django.contrib import messages
from django.db import DatabaseError
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from .forms import ContactForm, QuoteForm
from .models import Project


@require_GET
def health(request):
    return JsonResponse({'status': 'ok'})


def home(request):
    return render(request, 'website/index.html', {'projects': Project.objects.filter(published=True).order_by('pk')[:3]})


def about(request):
    return render(request, 'website/about.html')


def services(request):
    return render(request, 'website/services.html')


def projects(request):
    return render(request, 'website/projects.html', {
        'projects': Project.objects.filter(published=True).order_by('-pk'),
    })


def project_detail(request):
    key = request.GET.get('concept')
    if key:
        project = get_object_or_404(Project, seed_key=key, published=True)
    else:
        project = Project.objects.filter(published=True).order_by('pk').first()
    if project is None:
        return redirect('projects')
    return redirect(project.get_absolute_url())


def published_project(request, pk):
    project = get_object_or_404(Project, pk=pk, published=True)
    return render(request, 'website/project-detail.html', {'project': project})


def submission(request, form_class, template, anchor):
    form = form_class(request.POST if request.method == 'POST' else None)
    wants_json = request.headers.get("Accept") == "application/json"
    if form.is_valid():
        try:
            form.save()
        except DatabaseError:
            form.add_error(None, 'Unable to save your details. Please try again later.')
        else:
            if wants_json:
                return JsonResponse({'message': 'Thank you. We have received your submission.'})
            messages.success(request, 'Thank you. We have received your submission.', extra_tags=anchor)
            return redirect(request.path + '#' + anchor)
    if wants_json and request.method == 'POST':
        return JsonResponse({'errors': form.errors.get_json_data()}, status=400)
    return render(request, template, {'form': form})


@require_http_methods(['GET', 'POST'])
def contact(request):
    return submission(request, ContactForm, 'website/contact.html', 'contact-form')


@require_http_methods(['GET', 'POST'])
def request_quote(request):
    return submission(request, QuoteForm, 'website/request-a-quote.html', 'quote-form')
