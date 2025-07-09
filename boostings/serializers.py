
from rest_framework import serializers
from boostings.Enums.BoostingCriteria import BoostingCriteria
from categories.models import Category
from brands.models import Brand
from brands.serializers import BrandSerializer
from .models import BoostingRule
from categories.serializers import CategorySerializer
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

 
# Create a model serializer
class BoostingRuleSerializer(serializers.ModelSerializer):
    
    category_id = serializers.SlugRelatedField(
        many=False,
        write_only = True, 
        queryset= Category.objects.filter(language="en"),
        slug_field='integration_id',
        required= False
    )
    category = CategorySerializer(many=False, read_only=True)

    brand_id = serializers.PrimaryKeyRelatedField(
        many=False,
        write_only = True,  
        queryset=Brand.objects.all(),
        required= False
    )
    brand = BrandSerializer(many=False, read_only=True)

    score = serializers.FloatField(
        validators=[
            MinValueValidator(0.0),
            MaxValueValidator(1.0)
        ]
    )
    criteria = serializers.CharField(required= True)
    start_date = serializers.DateField(required= False, allow_null=True)
    end_date = serializers.DateField(required= False, allow_null=True)

    class Meta:
        model = BoostingRule
        fields = (
            'id','query', 'query_operation', 'score', 
            'criteria', 'category', 'category_id', 'brand', 'brand_id', 'product_sku',
            'start_date', 'end_date', 'status')
        extra_kwargs = {
            'query': {'min_length': 2},
            'category': {'read_only': True},
            'brand': {'read_only': True},
            'category_id': {'allow_blank': True, 'required': False, 'min_value': 1},
            'brand_id': {'allow_blank': True, 'required': False, 'min_value': 1},
        }
        read_only_fields = ['created_at']

    def validate(self, data):
        if data.get('start_date') and data.get('end_date') and data.get('end_date') <= data.get('start_date'):
            raise serializers.ValidationError({"end_date": "End date must be after start date"})
        
        if (data.get('criteria') == BoostingCriteria.CATEGORY.value and 
            (data.get('category_id') is None or data.get('brand_id') is not None or data.get('product_sku') is not None)):
            raise serializers.ValidationError({"criteria":"Category only required with this criteria"})
        
        if (data.get('criteria') == BoostingCriteria.BRAND.value and 
            (data.get('brand_id')  is None or data.get('category_id') is not None or data.get('product_sku') is not None)):
            raise serializers.ValidationError({"criteria":"Brand only required with this criteria"})
        
        
        if (data.get('criteria') == BoostingCriteria.PRODUCT.value and 
            (data.get('product_sku') is None or data.get('category_id') is not None or data.get('brand_id')  is not None)):
            raise serializers.ValidationError({"criteria":"Product only required with this criteria"})
        
        return data
    
    def to_representation(self, instance):
        """Customize the output representation"""
        data = super().to_representation(instance)

        if instance.end_date and instance.end_date < timezone.now().date():
            data["status"] = "ended"
        
        return data


