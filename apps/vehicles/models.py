from django.db import models

from apps.common import TimeStampedModel


class Vehicle(TimeStampedModel):
    class FuelType(models.TextChoices):
        DIESEL = 'DIESEL', 'Diesel'
        PETROL = 'PETROL', 'Petrol'
        ELECTRIC = 'ELECTRIC', 'Electric'
        HYBRID = 'HYBRID', 'Hybrid'

    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE', 'Active'
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'
        RETIRED = 'RETIRED', 'Retired'

    vehicle_id = models.CharField(max_length=32, unique=True)
    registration_number = models.CharField(max_length=32, unique=True)
    vehicle_type = models.CharField(max_length=60)
    model = models.CharField(max_length=80)
    manufacturer = models.CharField(max_length=80)
    fuel_type = models.CharField(max_length=16, choices=FuelType.choices)
    capacity = models.PositiveIntegerField(default=1)
    insurance_expiry = models.DateField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        ordering = ['registration_number']

    def __str__(self):
        return self.registration_number


class DriverAssignment(TimeStampedModel):
    driver = models.ForeignKey('drivers.Driver', on_delete=models.CASCADE, related_name='assignments')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='assignments')
    assigned_at = models.DateTimeField()
    released_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-assigned_at']

    def __str__(self):
        return f'{self.driver} -> {self.vehicle}'
