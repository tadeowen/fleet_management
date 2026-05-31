from rest_framework import decorators, response, viewsets

from apps.permissions import RolePermission

from .models import Notification
from .serializers import NotificationSerializer


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.select_related('recipient')
    serializer_class = NotificationSerializer
    permission_classes = [RolePermission]
    filterset_fields = ['recipient', 'notification_type', 'read']
    ordering_fields = ['created_at']

    def get_queryset(self):
        qs = super().get_queryset()
        if not self.request.user.is_superuser and self.request.user.role != 'ADMIN':
            return qs.filter(recipient=self.request.user)
        return qs

    @decorators.action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        notification = self.get_object()
        notification.read = True
        notification.save(update_fields=['read', 'updated_at'])
        return response.Response(self.get_serializer(notification).data)
