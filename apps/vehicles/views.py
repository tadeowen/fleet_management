from rest_framework import viewsets

from apps.permissions import RolePermission

from .models import DriverAssignment, Vehicle
from .serializers import DriverAssignmentSerializer, VehicleSerializer


class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [RolePermission]
    search_fields = ['vehicle_id', 'registration_number', 'model', 'manufacturer']
    filterset_fields = ['status', 'fuel_type', 'vehicle_type']
    ordering_fields = ['registration_number', 'insurance_expiry', 'created_at']


class DriverAssignmentViewSet(viewsets.ModelViewSet):
    queryset = DriverAssignment.objects.select_related('driver', 'vehicle')
    serializer_class = DriverAssignmentSerializer
    permission_classes = [RolePermission]
    filterset_fields = ['driver', 'vehicle', 'is_active']
