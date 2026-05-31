from django.conf import settings
from django.db import models

from apps.common import TimeStampedModel


class Report(TimeStampedModel):
    class ReportType(models.TextChoices):
        DRIVER = 'DRIVER', 'Driver'
        VEHICLE = 'VEHICLE', 'Vehicle'
        INCIDENT = 'INCIDENT', 'Incident'
        EVALUATION = 'EVALUATION', 'Evaluation'
        MONTHLY_SUMMARY = 'MONTHLY_SUMMARY', 'Monthly summary'

    class Format(models.TextChoices):
        PDF = 'PDF', 'PDF'
        EXCEL = 'EXCEL', 'Excel'

    title = models.CharField(max_length=180)
    report_type = models.CharField(max_length=32, choices=ReportType.choices)
    file_format = models.CharField(max_length=12, choices=Format.choices)
    generated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    parameters = models.JSONField(default=dict, blank=True)
    file_url = models.URLField(blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
