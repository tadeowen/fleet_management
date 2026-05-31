from rest_framework import serializers

from .models import Trip


class TripSerializer(serializers.ModelSerializer):
    fuel_efficiency = serializers.FloatField(read_only=True)

    class Meta:
        model = Trip
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'fuel_efficiency']
