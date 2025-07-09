
from rest_framework import serializers
from configurations.models import BoostingRulesOrder
from django.core.validators import MinValueValidator, MaxValueValidator

class BoostingRulesOrderSerializer(serializers.ModelSerializer):

    order = serializers.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(3)
        ]
    ) 
    class Meta:
        model = BoostingRulesOrder
        fields = ['entity_type', 'order']