from django.db import models

# Create your models here.
from django.db import models
import secrets

class APIKey(models.Model):
    key = models.CharField(max_length=40, unique=True)
    secret = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.key:
            self.key = self.generate_key()
        if not self.secret:
            self.secret = self.generate_secret()
        super().save(*args, **kwargs)

    @staticmethod
    def generate_key():
        return secrets.token_hex(20)

    @staticmethod
    def generate_secret():
        return secrets.token_hex(32)

    def __str__(self):
        return f"{self.key}'s API Key"
