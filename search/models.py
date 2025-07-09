from django.db import models
from django.utils import timezone
from .Enums.Language import Language
from .Enums.Device import Device
from .Enums.Platform import Platform
from categories.models import Category

# Create your models here.
class QueryLogs(models.Model):
  
  query = models.CharField(max_length=255)
  result = models.JSONField(default=list)
  num_of_result = models.IntegerField(default=0)

  language = models.CharField(
    max_length=10,
    choices=Language.choices(),
    default=Language.ENGLISH.value
    )
  
  platform = models.CharField(
    max_length=20,
    choices=Platform.choices(),
    default=Platform.APP.value
    )
  
  device = models.CharField(
    max_length=20,
    choices=Device.choices(),
    null=True
    )
  
  categories = models.ManyToManyField(Category, related_name='queryLogs')
  
  created_at = models.DateTimeField(default=timezone.now)

  class Meta:
    indexes = [
      models.Index(fields=["query"]),
    ]

  def __str__(self):
    return self.query
