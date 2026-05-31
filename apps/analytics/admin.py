"""Analytics app admin"""
from django.contrib import admin
from .models import DashboardMetrics

@admin.register(DashboardMetrics)
class DashboardMetricsAdmin(admin.ModelAdmin):
    list_display = ['date', 'total_drivers', 'active_drivers', 'total_trips', 'average_performance_score']
    list_filter = ['date']
    readonly_fields = ['date']
