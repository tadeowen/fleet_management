from django.contrib.auth import get_user_model
from rest_framework import viewsets

from apps.authentication.serializers import UserSerializer
from apps.permissions import RolePermission


class UserViewSet(viewsets.ModelViewSet):
    queryset = get_user_model().objects.all().order_by('username')
    serializer_class = UserSerializer
    permission_classes = [RolePermission]
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering_fields = ['username', 'email', 'role']
