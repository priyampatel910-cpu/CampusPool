from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(
        verbose_name="Email address",
        unique=True,
        blank=False,
        null=False,
     )

    year = models.PositiveIntegerField(
        verbose_name="College year",
        null=True,
     )

    REQUIRED_FIELDS = ['email']

    
    def __str__(self):
        return f"{self.username}"

