from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import DriverAssignmentViewSet, VehicleViewSet

router = DefaultRouter()
router.register('assignments', DriverAssignmentViewSet, basename='driver-assignments')
router.register('', VehicleViewSet, basename='vehicles')

urlpatterns = [path('', include(router.urls))]
