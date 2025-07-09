from rest_framework import serializers
 
from .models import SourceCode
 
# Create a model serializer
class SourceCodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SourceCode
        fields = ('id', 'name', 'code', 'is_active')