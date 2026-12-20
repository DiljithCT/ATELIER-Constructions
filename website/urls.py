
from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health, name='health'),
    path('projects/<int:pk>/', views.published_project, name='published_project'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('projects/', views.projects, name='projects'),
    path('project-detail/', views.project_detail, name='project_detail'),
    path('contact/', views.contact, name='contact'),
    path('request-a-quote/', views.request_quote, name='request_quote'),
]
