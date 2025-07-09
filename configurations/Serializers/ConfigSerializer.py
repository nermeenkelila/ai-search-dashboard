from rest_framework import serializers
from configurations.Serializers.BoostingRulesOrderSerializer import BoostingRulesOrderSerializer
from configurations.models import Config
from django.core.validators import MinValueValidator, MaxValueValidator

class ConfigSerializer(serializers.ModelSerializer):

    semantic_keyword_weight = serializers.FloatField(
        validators=[
            MinValueValidator(0.0),
            MaxValueValidator(1.0)
        ]
    )

    product_recommendations_count = serializers.IntegerField(
        validators=[
            MinValueValidator(3),
            MaxValueValidator(10)
        ]
    )

    boosting_rules_order = BoostingRulesOrderSerializer(many=True, required= False)
    class Meta:
        model = Config
        fields = ('semantic_keyword_weight', 'product_recommendations_count','is_enabled_autocomplete','boosting_rules_order')