from django.conf import settings
from django.db import models

from apps.common import TimeStampedModel


class Driver(TimeStampedModel):
    class Gender(models.TextChoices):
        FEMALE = 'FEMALE', 'Female'
        MALE = 'MALE', 'Male'
        OTHER = 'OTHER', 'Other'

    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE', 'Active'
        SUSPENDED = 'SUSPENDED', 'Suspended'
        INACTIVE = 'INACTIVE', 'Inactive'

    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    driver_id = models.CharField(max_length=32, unique=True)
    full_name = models.CharField(max_length=160)
    profile_photo = models.URLField(blank=True)
    gender = models.CharField(max_length=12, choices=Gender.choices)
    date_of_birth = models.DateField(null=True, blank=True)
    national_id = models.CharField(max_length=64, unique=True)
    license_number = models.CharField(max_length=64, unique=True)
    license_expiry_date = models.DateField()
    phone_number = models.CharField(max_length=32)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=160, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        ordering = ['full_name']

    def __str__(self):
        return f'{self.driver_id} - {self.full_name}'
