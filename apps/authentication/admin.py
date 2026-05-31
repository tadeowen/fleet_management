from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class FleetUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('Fleet access', {'fields': ('role', 'phone_number', 'email_verified')}),)
    list_display = ['username', 'email', 'role', 'is_active', 'is_staff']
