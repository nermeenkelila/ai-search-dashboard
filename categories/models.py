from django.db import models
from search.Enums.Language import Language
# Create your models here.
class Category(models.Model):
  
  name = models.CharField(max_length=100)
  language = models.CharField(
    max_length=10,
    choices=Language.choices(),
    default=Language.ENGLISH.value
    )
  integration_id = models.IntegerField()  

  class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

  def __str__(self):
    return self.name