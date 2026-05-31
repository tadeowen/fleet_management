from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrator'
        SUPERVISOR = 'SUPERVISOR', 'Supervisor'
        DRIVER = 'DRIVER', 'Driver'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.DRIVER)
    phone_number = models.CharField(max_length=32, blank=True)
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.get_full_name() or self.username
