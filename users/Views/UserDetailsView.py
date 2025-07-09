from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from users.Services.UserService import UserService
from injector import inject
from users.permissions import IsSuperAdmin, IsOwner
from users.docs.api_docs import users_details_docs

@users_details_docs
class UserDetailsView(APIView):

    @inject
    def __init__(self, service: UserService=None):
        self.service = service
    
    def get_permissions(self):
        if self.request.method in ['GET', 'PATCH']:
            permission_classes = [IsAuthenticated, IsSuperAdmin|IsOwner]
        else:
            permission_classes = [IsAuthenticated, IsSuperAdmin]
        return [permission() for permission in permission_classes]
    

    def get(self, request, id: int) -> Response:
       data, status = self.service.getById(id)
       return Response(data, status=status)
    
   
    def patch(self, request, id: int) -> Response:
       data, status = self.service.patch(request.data, id)
       return Response(data, status=status)
  
    def delete(self, request, id: int) -> Response:
        data, status = self.service.delete(id)
        return Response(data, status=status) 