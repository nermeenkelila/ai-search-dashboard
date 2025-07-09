
from app.Services.CommonService import CommonService
from boostings.Repositories.IBoostingRuleRepository import IBoostingRuleRepository
from boostings.serializers import BoostingRuleSerializer
from injector import inject
from rest_framework import status
from django.http.request import QueryDict
from rest_framework.response import Response
from integrations.Services.BoostingIntegration import BoostingIntegration
from rest_framework.utils import serializer_helpers
from boostings.Enums.Status import Status
class BoostingRuleService:

    @inject
    def __init__(self, repository: IBoostingRuleRepository, commonService: CommonService, IntegrationService: BoostingIntegration):
        self.repository = repository
        self.commonService = commonService
        self.IntegrationService = IntegrationService

    def get(self, query_params: QueryDict):
        data = query_params.dict()
        data = self.addFilters(data)
        items = self.repository.filter(**data)
        response, paginatedData = self.commonService.pagination(query_params, items)
        serializer = BoostingRuleSerializer(paginatedData, many=True)
        response['data'] = serializer.data
        return response
    
    def addFilters(self,data: dict):
        data.pop('page') if 'page' in data else None
        data.pop('page_size') if 'page_size' in data else None
        data = self.commonService.addMultiSelectFilter(data, 'criteria')
        data = self.commonService.addMultiSelectFilter(data, 'status')
        return data
    
    def post(self, data: dict):
        serializer = BoostingRuleSerializer(data=data)
        if serializer.is_valid():
            serializer.validated_data['category'] = serializer.validated_data.pop('category_id') if 'category_id' in serializer.validated_data else None
            serializer.validated_data['brand'] = serializer.validated_data.pop('brand_id') if 'brand_id' in serializer.validated_data else None
            instance = serializer.save()
            payload = self._setPayload(serializer.data)
            response, status_code = self.IntegrationService.post(payload)
            if status_code == status.HTTP_201_CREATED:
                return serializer.data, status.HTTP_201_CREATED
            else:
                instance.delete()
                return response, status_code
        return serializer.errors,  status.HTTP_400_BAD_REQUEST
    
    def patch(self, data: dict, id: int):
        try:
          Item = self.repository.get(id=id)
        except:
            error =  {"error": "Item not found"}
            return error, status.HTTP_404_NOT_FOUND

        serializer = BoostingRuleSerializer(Item, data=data, partial=True)
        if serializer.is_valid():
          serializer.save()
          validated_data = serializer.data
          validated_data['status'] =  True if 'status' in validated_data and validated_data['status'] == Status.ACTIVE.value else False
          response, status_code = self.IntegrationService.patch(validated_data, id)
          if status_code != status.HTTP_200_OK:
                return response, status_code
          return serializer.data, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    
    def _setPayload(self, data: serializer_helpers.ReturnDict):
        data['integration_id'] = data['id']
        data.pop('id')
        if 'category' in data and data['category'] != None:
            data['category_integration_id'] = str(data['category']['integration_id'])
            data.pop('category')
        if 'brand' in data and data['brand'] != None: 
            data['brand'].pop('id')
        if 'start_date' in data and data['start_date'] != None:    
            data['start_time'] = data.pop('start_date')
        data['end_time'] = data.pop('end_date') if 'end_date' in data else None
        data['status'] =  True if 'status' in data and data['status'] == Status.ACTIVE.value else False
        data['criteria'] = str.capitalize(data['criteria'])
        return data
    
    def delete(self, id: int):
        try:
            Item = self.repository.get(id=id)
        except:
            error =  {"error": "Item not found"}
            return error, status.HTTP_404_NOT_FOUND
        response, status_code = self.IntegrationService.delete(id)
        if status_code != status.HTTP_204_NO_CONTENT:
            return response, status_code
        Item.delete()
        return {"message": "Item deleted"}, status.HTTP_204_NO_CONTENT
        
