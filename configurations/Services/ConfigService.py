from injector import inject
from configurations.Repositories.IConfigRepository import IConfigRepository
from configurations.Serializers.ConfigSerializer import ConfigSerializer
from rest_framework import status

class ConfigService:
    @inject
    def __init__(self, repository: IConfigRepository):
        self.repository = repository

    def get(self):
        item = self.repository.filter(is_default=False)
        if not item:
            item = self.repository.filter(is_default=True)
        serializer = ConfigSerializer(item, many=True)
        return serializer
    
    def updateOrCreate(self, data: dict):
        serializer = ConfigSerializer(data=data)
        if serializer.is_valid():
            boosting_rules = serializer.validated_data.pop('boosting_rules_order', [])
            response, created = self.repository.updateOrCreate(serializer.validated_data)
            
            for rule_order in boosting_rules:
                self.repository.updateOrCreateChild(response, rule_order)

            item = ConfigSerializer(response)
            if(created):
                return item.data, status.HTTP_201_CREATED
            return item.data, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    
    def reset(self):
        defaultData = self.repository.getFirstRow(is_default=True)
        targetRow =self.repository.getFirstRow(is_default=False)
        input = dict()
        input['semantic_keyword_weight'] = defaultData.semantic_keyword_weight
        input['product_recommendations_count'] = defaultData.product_recommendations_count
        serializer = ConfigSerializer(targetRow, data=input) 
        if serializer.is_valid():
            serializer.save()
            return serializer.data, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST