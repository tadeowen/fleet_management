from django.db import models

from apps.common import TimeStampedModel


class Incident(TimeStampedModel):
    class IncidentType(models.TextChoices):
        ACCIDENT = 'ACCIDENT', 'Accident'
        SPEEDING = 'SPEEDING', 'Speeding'
        TRAFFIC_VIOLATION = 'TRAFFIC_VIOLATION', 'Traffic violation'
        CUSTOMER_COMPLAINT = 'CUSTOMER_COMPLAINT', 'Customer complaint'
        VEHICLE_MISUSE = 'VEHICLE_MISUSE', 'Vehicle misuse'
        DELAYED_ARRIVAL = 'DELAYED_ARRIVAL', 'Delayed arrival'

    class Severity(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'
        CRITICAL = 'CRITICAL', 'Critical'

    class Status(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        INVESTIGATING = 'INVESTIGATING', 'Investigating'
        RESOLVED = 'RESOLVED', 'Resolved'

    incident_id = models.CharField(max_length=32, unique=True)
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, related_name='incidents')
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.SET_NULL, null=True, blank=True, related_name='incidents')
    incident_type = models.CharField(max_length=32, choices=IncidentType.choices)
    description = models.TextField()
    severity = models.CharField(max_length=16, choices=Severity.choices)
    date = models.DateTimeField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.OPEN)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.incident_id
