"""Analytics Models"""
from django.db import models
from apps.drivers.models import Driver

class DashboardMetrics(models.Model):
    """Store dashboard metrics for quick retrieval"""
    date = models.DateField(auto_now_add=True)
    total_drivers = models.IntegerField(default=0)
    active_drivers = models.IntegerField(default=0)
    total_vehicles = models.IntegerField(default=0)
    total_trips = models.IntegerField(default=0)
    total_incidents = models.IntegerField(default=0)
    average_performance_score = models.FloatField(default=0.0)
    fuel_efficiency_average = models.FloatField(default=0.0)
    
    class Meta:
        db_table = 'dashboard_metrics'
        verbose_name = 'Dashboard Metrics'
        verbose_name_plural = 'Dashboard Metrics'
        ordering = ['-date']
        unique_together = ['date']
