from django.db import models

# Create your models here.
class Brand(models.Model):
  
  name = models.CharField(max_length=100)
  ar_name = models.CharField(max_length=200, null=True)

  class Meta:
        verbose_name = "Brand"
        verbose_name_plural = "Brands"

  def __str__(self):
    return self.name