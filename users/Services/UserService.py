
from app.Services.CommonService import CommonService
from boostings.Repositories.IBoostingRuleRepository import IBoostingRuleRepository
from boostings.serializers import BoostingRuleSerializer
from injector import inject
from rest_framework import status
from django.http.request import QueryDict
from rest_framework.response import Response
from users.Repositories.IUserRepository import IUserRepository
from users.Serializers.UserSerializer import UserSerializer
from users.Services.PasswordResetService import PasswordResetService
from django.contrib.auth.hashers import make_password

class UserService:

    @inject
    def __init__(self, repository: IUserRepository, commonService: CommonService, passwordResetService: PasswordResetService):
        self.repository = repository
        self.commonService = commonService
        self.passwordResetService = passwordResetService

    def get(self, query_params: QueryDict):
        items = self.repository.filter(is_superuser=0, is_active=1)
        response, paginatedData = self.commonService.pagination(query_params, items)
        serializer = UserSerializer(paginatedData, many=True)
        response['data'] = serializer.data
        return response
    
    def post(self, data: dict):
        data['username'] = data['email'].split('@')[0]
        serializer = UserSerializer(data=data)
        if serializer.is_valid():
            if 'password' in serializer.validated_data:
                serializer.validated_data['password'] = make_password(serializer.validated_data['password'])
            user = serializer.save()
            if user:
                self.passwordResetService.request(data)
                return serializer.data, status.HTTP_201_CREATED
        return serializer.errors,  status.HTTP_400_BAD_REQUEST
    
    def getById(self, id: int):
        try:
          Item = self.repository.get(id=id)
        except:
            error =  {"error": "Item not found"}
            return error, status.HTTP_404_NOT_FOUND
        serializer = UserSerializer(Item)
        return serializer.data, status.HTTP_200_OK
    
    def patch(self, data: dict, id: int):
        try:
          Item = self.repository.get(id=id)
        except:
            error =  {"error": "Item not found"}
            return error, status.HTTP_404_NOT_FOUND

        serializer = UserSerializer(Item, data=data, partial=True)
        if serializer.is_valid(): 
          serializer.save()
          return serializer.data, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    
    def delete(self, id: int):
        try:
          Item = self.repository.get(id=id)
          Item.delete()
        except:
            error =  {"error": "Item not found"}
            return error, status.HTTP_404_NOT_FOUND
        return {"message": "Item deleted"}, status.HTTP_204_NO_CONTENT

        
    
    
