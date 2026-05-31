from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS or getattr(request.user, 'role', '') == 'ADMIN'


class RolePermission(BasePermission):
    allowed_roles = {
        'UserViewSet': {'ADMIN'},
        'DriverViewSet': {'ADMIN', 'SUPERVISOR'},
        'VehicleViewSet': {'ADMIN', 'SUPERVISOR'},
        'TripViewSet': {'ADMIN', 'SUPERVISOR'},
        'IncidentViewSet': {'ADMIN', 'SUPERVISOR'},
        'EvaluationViewSet': {'ADMIN', 'SUPERVISOR', 'DRIVER'},
        'RecommendationViewSet': {'ADMIN', 'SUPERVISOR', 'DRIVER'},
        'ReportViewSet': {'ADMIN', 'SUPERVISOR', 'DRIVER'},
        'NotificationViewSet': {'ADMIN', 'SUPERVISOR', 'DRIVER'},
    }

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.user.is_superuser:
            return True
        roles = self.allowed_roles.get(view.__class__.__name__, {'ADMIN'})
        return getattr(request.user, 'role', '') in roles
