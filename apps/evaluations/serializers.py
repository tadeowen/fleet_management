from rest_framework import serializers

from .models import Evaluation


class EvaluationSerializer(serializers.ModelSerializer):
    driver_name = serializers.CharField(source='driver.full_name', read_only=True)

    class Meta:
        model = Evaluation
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'performance_score', 'trend']
