from rest_framework import viewsets

from apps.permissions import RolePermission

from .models import Driver
from .serializers import DriverSerializer


class DriverViewSet(viewsets.ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer
    permission_classes = [RolePermission]
    search_fields = ['driver_id', 'full_name', 'license_number', 'phone_number', 'email']
    filterset_fields = ['status', 'gender']
    ordering_fields = ['full_name', 'driver_id', 'license_expiry_date', 'created_at']
