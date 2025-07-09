from injector import inject
import rest_framework.permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from users.Services.PasswordResetService import PasswordResetService
from users.docs.api_docs import password_reset_confirm_docs
from rest_framework.permissions import AllowAny
@password_reset_confirm_docs
class PasswordResetView(APIView):

    permission_classes = [AllowAny]

    @inject
    def __init__(self, service: PasswordResetService=None):
        self.service = service
        
    def post(self, request):
        data, status = self.service.confirm(request.data)
        return Response(data, status=status)