from rest_framework import viewsets

from apps.evaluations.services import evaluate_driver
from apps.permissions import RolePermission

from .models import Incident
from .serializers import IncidentSerializer


class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.select_related('driver', 'vehicle')
    serializer_class = IncidentSerializer
    permission_classes = [RolePermission]
    search_fields = ['incident_id', 'description', 'driver__full_name', 'vehicle__registration_number']
    filterset_fields = ['incident_type', 'severity', 'status', 'driver', 'vehicle']
    ordering_fields = ['date', 'severity', 'created_at']

    def perform_create(self, serializer):
        incident = serializer.save()
        evaluate_driver(incident.driver)

    def perform_update(self, serializer):
        incident = serializer.save()
        evaluate_driver(incident.driver)
