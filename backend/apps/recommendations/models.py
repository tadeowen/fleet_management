from django.db import models

from apps.common import TimeStampedModel


class Recommendation(TimeStampedModel):
    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'

    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, related_name='recommendations')
    evaluation = models.ForeignKey('evaluations.Evaluation', on_delete=models.CASCADE, related_name='recommendations')
    category = models.CharField(max_length=60)
    message = models.TextField()
    priority = models.CharField(max_length=12, choices=Priority.choices, default=Priority.MEDIUM)
    resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['resolved', '-created_at']

    def __str__(self):
        return f'{self.driver} - {self.category}'
