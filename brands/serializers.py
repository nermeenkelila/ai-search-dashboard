from rest_framework import serializers
 
from .models import Brand
 
# Create a model serializer
class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ('id', 'name', 'ar_name')