from django.db import models
from search.models import QueryLogs
from django.utils import timezone


# Create your models here.
class ClientInteraction(models.Model):

    query = models.ForeignKey(QueryLogs, on_delete=models.CASCADE)
    is_clicked = models.BooleanField(default=False)
    is_converted = models.BooleanField(default=False)
    is_added_to_cart = models.BooleanField(default=False)
    is_purchased = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(null= True)

    def __str__(self):
        return self.query.query


