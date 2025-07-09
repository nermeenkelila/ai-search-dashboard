
from rest_framework import serializers
from categories.models import Category
from .models import QueryLogs
 
# Create a model serializer
class QueryLogsSerializer(serializers.ModelSerializer):
    
    categories = serializers.SlugRelatedField(
        many=True, 
        queryset= Category.objects.filter(language="en"),
        slug_field='integration_id'
    )
    class Meta:
        model = QueryLogs
        fields = ('id','query', 'result','num_of_result','language','device','platform','categories','created_at')
        extra_kwargs = {
            'query': {'min_length': 2},
            'result': {'required': False}
        }
        read_only_fields = ['created_at']

    def create(self, validated_data):
        categories = validated_data.pop('categories', [])
        queryLogs = QueryLogs.objects.create(**validated_data)
        queryLogs.categories.set(categories)
        return queryLogs

