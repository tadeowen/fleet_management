from django.contrib import admin

from .models import Trip


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ['trip_id', 'driver', 'vehicle', 'route', 'status', 'start_time']
    search_fields = ['trip_id', 'route', 'driver__full_name', 'vehicle__registration_number']
    list_filter = ['status']
