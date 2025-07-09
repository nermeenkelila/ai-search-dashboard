from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from configurations.Services.ConfigService import ConfigService
from injector import inject
from configurations.docs.api_docs import reset_configurations_docs
from users.permissions import IsSearchManager, IsSuperAdmin

@reset_configurations_docs
class ResetConfigView(APIView):

    permission_classes = [IsAuthenticated, IsSuperAdmin|IsSearchManager]

    @inject
    def __init__(self, service: ConfigService=None):
        self.service = service

    def post(self, request) -> Response:
        data, status = self.service.reset()
        return Response(data, status=status)