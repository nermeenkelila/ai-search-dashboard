
from rest_framework import serializers
 
from search.models import QueryLogs
from .models import ClientInteraction
from search.serializers import QueryLogsSerializer
 
# Create a model serializer
class ClientInteractionSerializer(serializers.ModelSerializer):

    query_id = serializers.PrimaryKeyRelatedField(
        many=False, queryset=QueryLogs.objects.all()
    )
    class Meta:
        model = ClientInteraction
        fields = ('id', 'query_id', 'is_clicked', 'is_converted', 'is_added_to_cart', 'is_purchased', 'created_at')
        read_only_fields = ['created_at']
        extra_kwargs = {'query': {'read_only': True}}

