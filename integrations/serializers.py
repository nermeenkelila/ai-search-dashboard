from rest_framework import serializers
 
from .models import APIKey
 
# Create a model serializer
class APIKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = APIKey
        fields = ('id', 'key','secret', 'created_at', 'is_active')
        read_only_fields = ['id', 'key','secret', 'created_at', 'is_active']