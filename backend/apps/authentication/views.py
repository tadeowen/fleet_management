from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import FleetTokenSerializer, UserSerializer


class FleetTokenView(TokenObtainPairView):
    serializer_class = FleetTokenSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]
