from django.db import models
from django.utils import timezone
import rest_framework
from boostings.Enums.Status import Status
from categories.models import Category
from brands.models import Brand
from .Enums.Operation import Operation
from .Enums.BoostingCriteria import BoostingCriteria

# Create your models here.
class BoostingRule(models.Model):
    query = models.CharField(max_length=255)
    query_operation = models.CharField(
        max_length=10,
        choices=Operation.choices(),
        default=Operation.CONTAINS.value
    )

    score = models.FloatField(default=0)
    criteria = models.CharField(
        max_length=10,
        choices=BoostingCriteria.choices(),
        null=True
    )
    
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, null=True)

    product_sku = models.CharField(
        max_length=100,
        null=True
    )
    
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)
    status = models.CharField(
        max_length= 20,
        choices= Status.choices(),
        default= Status.ACTIVE.value
    )
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.query
