
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from users.Serializers.UserSerializer import UserSerializer
from users.docs.api_docs import users_docs
from users.permissions import IsSuperAdmin
from injector import inject
from users.Services.UserService import UserService

@users_docs
class UserView(APIView):
    permission_classes = [IsAuthenticated, IsSuperAdmin]

    @inject
    def __init__(self, service: UserService=None):
        self.service = service

    def get(self, request) -> Response:
        response = self.service.get(request.query_params)
        return Response(response, status=200)
    
    def post(self, request) -> Response:
        data, status = self.service.post(request.data)
        return Response(data, status=status)