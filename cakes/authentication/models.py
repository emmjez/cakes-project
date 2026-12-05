from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class RoleChoice(models.TextChoices):

    ADMIN = 'Admin' , 'Admin'

    USER = 'User' , 'User'

class Profile(AbstractUser):

    role = models.CharField(
        max_length=20,
        choices=RoleChoice.choices,
        default=RoleChoice.USER,
    )


    class Meta :

        swappable = 'AUTH_USER_MODEL'
        verbose_name = 'profiles'
        verbose_name_plural = 'profiles'

    def __str__(self):
        return self.username
