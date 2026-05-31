from django.contrib import admin

from .models import Incident


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = ['incident_id', 'driver', 'incident_type', 'severity', 'status', 'date']
    search_fields = ['incident_id', 'driver__full_name', 'description']
    list_filter = ['incident_type', 'severity', 'status']
