# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models
from search.Enums.Language import Language

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150, null=True)
    password = models.CharField(max_length=128, null=True)
    # Add any additional fields here

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email
    
class Settings(models.Model):
    customUser = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='settings')

    preferred_language =  models.CharField(
    max_length=10,
    choices=Language.choices(),
    default=Language.ENGLISH.value
    )

    is_enabled_2FA = models.BooleanField(default=False)

