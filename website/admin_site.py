from datetime import date

from django.contrib.admin import AdminSite
from django.utils import timezone

from .models import ContactEnquiry, Project, QuoteRequest


class AtelierAdminSite(AdminSite):
    site_header = 'ATELIER CONSTRUCT'
    site_title = 'ATELIER CONSTRUCT administration'
    index_title = 'Dashboard'

    def index(self, request, extra_context=None):
        today = timezone.localdate()
        month_starts = []
        year, month = today.year, today.month
        for _ in range(6):
            month_starts.append(date(year, month, 1))
            month -= 1
            if month == 0:
                month, year = 12, year - 1
        month_starts.reverse()

        enquiry_months = []
        for index, start in enumerate(month_starts):
            if index + 1 < len(month_starts):
                end = month_starts[index + 1]
            elif start.month == 12:
                end = date(start.year + 1, 1, 1)
            else:
                end = date(start.year, start.month + 1, 1)
            enquiry_months.append({
                'label': start.strftime('%b'),
                'count': ContactEnquiry.objects.filter(
                    created_at__date__gte=start,
                    created_at__date__lt=end,
                ).count(),
            })

        project_count = Project.objects.count()
        published_count = Project.objects.filter(published=True).count()
        context = {
            'dashboard_stats': {
                'projects': project_count,
                'published_projects': published_count,
                'draft_projects': project_count - published_count,
                'contact_enquiries': ContactEnquiry.objects.count(),
                'new_enquiries': ContactEnquiry.objects.filter(reviewed=False).count(),
                'quote_requests': QuoteRequest.objects.count(),
            },
            'recent_enquiries': ContactEnquiry.objects.order_by('-created_at')[:5],
            'project_chart': [
                {'label': 'Published', 'count': published_count, 'tone': 'primary'},
                {'label': 'Drafts', 'count': project_count - published_count, 'tone': 'muted'},
            ],
            'enquiry_months': enquiry_months,
        }
        if extra_context:
            context.update(extra_context)
        return super().index(request, context)


admin_site = AtelierAdminSite(name='admin')
