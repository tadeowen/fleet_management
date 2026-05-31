from django.contrib import admin

from .models import Recommendation


@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):
    list_display = ['driver', 'category', 'priority', 'resolved', 'created_at']
    list_filter = ['priority', 'resolved', 'category']
