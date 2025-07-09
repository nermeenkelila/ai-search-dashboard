
from rest_framework import serializers
 
from .models import Category
 
# Create a model serializer
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name', 'language','integration_id')

