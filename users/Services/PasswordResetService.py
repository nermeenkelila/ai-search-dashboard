
from app.Services.CommonService import CommonService
from boostings.Repositories.IBoostingRuleRepository import IBoostingRuleRepository
from boostings.serializers import BoostingRuleSerializer
from injector import inject
from rest_framework import status
from users.Repositories.IUserRepository import IUserRepository
from users.Serializers.EditPasswordSerializer import EditPasswordSerializer
from users.Serializers.PasswordResetRequestSerializer import PasswordResetRequestSerializer
from users.Serializers.PasswordResetSerializer import PasswordResetSerializer

class PasswordResetService:

    @inject
    def __init__(self, repository: IUserRepository):
        self.repository = repository

    def request(self, data: dict):
        serializer = PasswordResetRequestSerializer(data=data, repository=self.repository)
        if serializer.is_valid():
            serializer.save()
            return {"message": "Password reset link sent to your email."}, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    
    def confirm(self, data: dict):
        serializer = PasswordResetSerializer(data=data, repository=self.repository)
        if serializer.is_valid():
            serializer.save()
            return {"message": "Password reset successfully."}, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    
    def editPassword(self, request: dict):
        serializer = EditPasswordSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return {"message": "Password reset successfully."}, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    


  

        
    
    
