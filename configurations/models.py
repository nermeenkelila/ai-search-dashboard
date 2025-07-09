from django.db import models

class Config(models.Model):
    semantic_keyword_weight = models.FloatField()
    product_recommendations_count = models.IntegerField()
    is_enabled_autocomplete = models.BooleanField(default=True)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.semantic_keyword_weight}"

class BoostingRulesOrder(models.Model):
    class EntityType(models.TextChoices):
        PRODUCT = 'product', 'Product'
        BRAND = 'brand', 'Brand'
        CATEGORY = 'category', 'Category'

    config = models.ForeignKey(Config, on_delete=models.CASCADE, related_name='boosting_rules_order')
    entity_type = models.CharField(
        max_length=10,
        choices=EntityType.choices,
    )
    order = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.entity_type} (Order: {self.order})"
    