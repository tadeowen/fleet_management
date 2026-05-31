from django.contrib import admin

from .models import Driver


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ['driver_id', 'full_name', 'license_number', 'status', 'license_expiry_date']
    search_fields = ['driver_id', 'full_name', 'license_number']
    list_filter = ['status', 'gender']
