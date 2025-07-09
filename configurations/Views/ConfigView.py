from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from configurations.Services.ConfigService import ConfigService
from injector import inject
from configurations.docs.api_docs import configurations_docs
from users.permissions import IsSearchManager, IsSuperAdmin

@configurations_docs
class ConfigView(APIView):

    permission_classes = [IsAuthenticated, IsSuperAdmin|IsSearchManager]

    @inject
    def __init__(self, service: ConfigService=None):
        self.service = service

    def get(self, request) -> Response:
        serializer = self.service.get()
        return Response(serializer.data, status=200)

    def post(self, request) -> Response:
        data, status = self.service.updateOrCreate(request.data)
        return Response(data, status=status)