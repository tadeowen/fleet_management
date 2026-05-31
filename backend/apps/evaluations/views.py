from rest_framework import decorators, response, viewsets

from apps.drivers.models import Driver
from apps.permissions import RolePermission

from .models import Evaluation
from .serializers import EvaluationSerializer
from .services import evaluate_driver


class EvaluationViewSet(viewsets.ModelViewSet):
    queryset = Evaluation.objects.select_related('driver')
    serializer_class = EvaluationSerializer
    permission_classes = [RolePermission]
    filterset_fields = ['driver', 'trend', 'period_start', 'period_end']
    ordering_fields = ['performance_score', 'period_end', 'safety_score']

    @decorators.action(detail=False, methods=['post'])
    def run(self, request):
        driver_id = request.data.get('driver')
        drivers = Driver.objects.filter(id=driver_id) if driver_id else Driver.objects.all()
        evaluations = [evaluate_driver(driver) for driver in drivers]
        return response.Response(self.get_serializer(evaluations, many=True).data)

    @decorators.action(detail=False, methods=['get'])
    def rankings(self, request):
        queryset = self.get_queryset().order_by('-period_end', '-performance_score')[:50]
        return response.Response(self.get_serializer(queryset, many=True).data)
