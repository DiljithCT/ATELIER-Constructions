from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin, UserAdmin
from django.contrib.auth.models import Group, User

from .admin_site import admin_site
from .models import ContactEnquiry, Project, QuoteRequest


class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at', 'reviewed')
    list_filter = ('reviewed', 'created_at')
    search_fields = ('name', 'email', 'phone')

    def has_add_permission(self, request):
        return False

    def get_readonly_fields(self, request, obj=None):
        return [field.name for field in self.model._meta.fields
                if field.name not in ('id', 'reviewed')]


class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'location', 'published')
    list_filter = ('published', 'category')
    search_fields = ('title', 'location')


admin_site.register(ContactEnquiry, SubmissionAdmin)
admin_site.register(QuoteRequest, SubmissionAdmin)
admin_site.register(Project, ProjectAdmin)
admin_site.register(User, UserAdmin)
admin_site.register(Group, GroupAdmin)
