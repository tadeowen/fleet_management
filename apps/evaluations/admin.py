from django.contrib import admin

from .models import Evaluation


@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ['driver', 'period_start', 'period_end', 'performance_score', 'trend']
    list_filter = ['trend', 'period_end']
