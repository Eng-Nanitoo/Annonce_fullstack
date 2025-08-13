from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Utilisateurs(AbstractUser):
    role = models.CharField(max_length=20, choices=[
        ('client', 'Client'),
        ('admin', 'Admin'),
    ], default='client')
    telephone = models.CharField(max_length=8)

    def __str__(self):
        return self.username