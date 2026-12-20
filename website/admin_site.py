from django.contrib.admin import AdminSite
from django.db.models import Count

from .models import ContactEnquiry, Project, QuoteRequest


class AtelierAdminSite(AdminSite):
    site_header = 'ATELIER CONSTRUCT'
    site_title = 'ATELIER CONSTRUCT administration'
    index_title = 'Studio overview'

    def index(self, request, extra_context=None):
        context = {
            'dashboard_stats': {
                'projects': Project.objects.count(),
                'published_projects': Project.objects.filter(published=True).count(),
                'draft_projects': Project.objects.filter(published=False).count(),
                'contact_enquiries': ContactEnquiry.objects.count(),
                'new_enquiries': ContactEnquiry.objects.filter(reviewed=False).count(),
                'quote_requests': QuoteRequest.objects.count(),
            },
            'recent_enquiries': ContactEnquiry.objects.order_by('-created_at')[:5],
        }
        if extra_context:
            context.update(extra_context)
        return super().index(request, context)


admin_site = AtelierAdminSite(name='admin')
