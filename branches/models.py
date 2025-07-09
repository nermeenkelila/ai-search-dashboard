from django.db import models

# Create your models here.
class SourceCode(models.Model):
  
  name = models.CharField(max_length=100)
  code = models.CharField(max_length=200)
  is_active = models.BooleanField(default=True)


  def __str__(self):
    return self.name