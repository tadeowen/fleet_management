from django.conf import settings
from django.db import models

from apps.common import TimeStampedModel


class Notification(TimeStampedModel):
    class NotificationType(models.TextChoices):
        LOW_PERFORMANCE = 'LOW_PERFORMANCE', 'Low performance'
        NEW_EVALUATION = 'NEW_EVALUATION', 'New evaluation'
        NEW_INCIDENT = 'NEW_INCIDENT', 'New incident'
        LICENSE_EXPIRY = 'LICENSE_EXPIRY', 'License expiry'
        INSURANCE_EXPIRY = 'INSURANCE_EXPIRY', 'Insurance expiry'

    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=32, choices=NotificationType.choices)
    title = models.CharField(max_length=160)
    message = models.TextField()
    read = models.BooleanField(default=False)
    emailed = models.BooleanField(default=False)

    class Meta:
        ordering = ['read', '-created_at']

    def __str__(self):
        return self.title
