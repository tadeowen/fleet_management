from django.contrib import admin

from .common import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['action', 'entity', 'entity_id', 'actor', 'created_at']
    search_fields = ['action', 'entity', 'entity_id']
