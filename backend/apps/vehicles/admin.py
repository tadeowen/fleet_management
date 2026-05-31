from django.contrib import admin

from .models import DriverAssignment, Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['registration_number', 'vehicle_type', 'manufacturer', 'status', 'insurance_expiry']
    search_fields = ['registration_number', 'vehicle_id', 'model']
    list_filter = ['status', 'fuel_type']


@admin.register(DriverAssignment)
class DriverAssignmentAdmin(admin.ModelAdmin):
    list_display = ['driver', 'vehicle', 'assigned_at', 'released_at', 'is_active']
    list_filter = ['is_active']
