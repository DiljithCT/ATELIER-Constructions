from django.contrib import admin

from .models import ContactEnquiry, Project, QuoteRequest

admin.site.site_header = 'Atelier Construct'
admin.site.site_title = 'Atelier Construct administration'


@admin.register(ContactEnquiry, QuoteRequest)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at', 'reviewed')
    list_filter = ('reviewed', 'created_at')
    search_fields = ('name', 'email', 'phone')

    def has_add_permission(self, request):
        return False

    def get_readonly_fields(self, request, obj=None):
        return [field.name for field in self.model._meta.fields
                if field.name not in ('id', 'reviewed')]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'location', 'published')
    list_filter = ('published', 'category')
    search_fields = ('title', 'location')
