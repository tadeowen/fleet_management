from rest_framework import viewsets

from apps.permissions import RolePermission

from .models import Recommendation
from .serializers import RecommendationSerializer


class RecommendationViewSet(viewsets.ModelViewSet):
    queryset = Recommendation.objects.select_related('driver', 'evaluation')
    serializer_class = RecommendationSerializer
    permission_classes = [RolePermission]
    search_fields = ['driver__full_name', 'message', 'category']
    filterset_fields = ['driver', 'priority', 'resolved', 'category']
    ordering_fields = ['created_at', 'priority']
