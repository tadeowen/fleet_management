from rest_framework import decorators, response, viewsets

from apps.evaluations.services import evaluate_driver
from apps.permissions import RolePermission

from .models import Trip
from .serializers import TripSerializer


class TripViewSet(viewsets.ModelViewSet):
    queryset = Trip.objects.select_related('driver', 'vehicle')
    serializer_class = TripSerializer
    permission_classes = [RolePermission]
    search_fields = ['trip_id', 'route', 'driver__full_name', 'vehicle__registration_number']
    filterset_fields = ['status', 'driver', 'vehicle']
    ordering_fields = ['start_time', 'distance_km', 'average_speed_kph']

    @decorators.action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        trip = self.get_object()
        serializer = self.get_serializer(trip, data={**request.data, 'status': Trip.Status.COMPLETED}, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        evaluation = evaluate_driver(trip.driver)
        return response.Response({'trip': serializer.data, 'evaluation_id': evaluation.id})
