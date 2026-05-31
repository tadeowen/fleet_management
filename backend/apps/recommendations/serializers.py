from rest_framework import serializers

from .models import Recommendation


class RecommendationSerializer(serializers.ModelSerializer):
    driver_name = serializers.CharField(source='driver.full_name', read_only=True)

    class Meta:
        model = Recommendation
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
