from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUsers(AbstractUser):
    age = models.PositiveIntegerField(default=18)
    birth_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    REQUIRED_FIELDS = ['first_name','last_name','age','birth_date']

    def __str__(self):
        return self.email