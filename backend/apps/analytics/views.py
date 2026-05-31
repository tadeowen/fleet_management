from django.db.models import Avg, Count, Sum
from django.db.models.functions import TruncMonth
from rest_framework import permissions, views
from rest_framework.response import Response

from apps.drivers.models import Driver
from apps.evaluations.models import Evaluation
from apps.incidents.models import Incident
from apps.trips.models import Trip
from apps.vehicles.models import Vehicle


class DashboardView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        latest_scores = Evaluation.objects.order_by('-period_end')[:100]
        incident_trends = (
            Incident.objects.annotate(month=TruncMonth('date'))
            .values('month')
            .annotate(count=Count('id'))
            .order_by('month')
        )
        fuel_trends = (
            Trip.objects.annotate(month=TruncMonth('start_time'))
            .values('month')
            .annotate(fuel=Sum('fuel_consumed_litres'), distance=Sum('distance_km'))
            .order_by('month')
        )
        ranking = Evaluation.objects.select_related('driver').order_by('-period_end', '-performance_score')[:10]
        return Response(
            {
                'totals': {
                    'drivers': Driver.objects.count(),
                    'active_drivers': Driver.objects.filter(status=Driver.Status.ACTIVE).count(),
                    'vehicles': Vehicle.objects.count(),
                    'trips': Trip.objects.count(),
                    'incidents': Incident.objects.count(),
                    'average_performance_score': latest_scores.aggregate(avg=Avg('performance_score'))['avg'] or 0,
                },
                'incident_trends': list(incident_trends),
                'fuel_trends': list(fuel_trends),
                'rankings': [
                    {
                        'driver': item.driver.full_name,
                        'score': item.performance_score,
                        'trend': item.trend,
                    }
                    for item in ranking
                ],
            }
        )
