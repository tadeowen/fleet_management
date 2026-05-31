from django.db import models

from apps.common import TimeStampedModel


class Evaluation(TimeStampedModel):
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, related_name='evaluations')
    period_start = models.DateField()
    period_end = models.DateField()
    safety_score = models.DecimalField(max_digits=5, decimal_places=2)
    attendance_score = models.DecimalField(max_digits=5, decimal_places=2)
    punctuality_score = models.DecimalField(max_digits=5, decimal_places=2)
    fuel_efficiency_score = models.DecimalField(max_digits=5, decimal_places=2)
    customer_satisfaction_score = models.DecimalField(max_digits=5, decimal_places=2)
    performance_score = models.DecimalField(max_digits=5, decimal_places=2)
    trend = models.CharField(max_length=24, default='stable')

    class Meta:
        ordering = ['-period_end', '-performance_score']
        unique_together = ['driver', 'period_start', 'period_end']

    def __str__(self):
        return f'{self.driver} {self.performance_score}'
