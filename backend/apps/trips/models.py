from django.db import models

from apps.common import TimeStampedModel


class Trip(TimeStampedModel):
    class Status(models.TextChoices):
        PLANNED = 'PLANNED', 'Planned'
        ACTIVE = 'ACTIVE', 'Active'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    trip_id = models.CharField(max_length=32, unique=True)
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, related_name='trips')
    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.CASCADE, related_name='trips')
    route = models.CharField(max_length=220)
    distance_km = models.DecimalField(max_digits=9, decimal_places=2)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    scheduled_arrival = models.DateTimeField(null=True, blank=True)
    fuel_consumed_litres = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    average_speed_kph = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    customer_rating = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PLANNED)

    class Meta:
        ordering = ['-start_time']

    def __str__(self):
        return self.trip_id

    @property
    def fuel_efficiency(self):
        if not self.fuel_consumed_litres:
            return 0
        return float(self.distance_km) / float(self.fuel_consumed_litres)
