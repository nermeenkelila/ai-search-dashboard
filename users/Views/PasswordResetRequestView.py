
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from users.Services.PasswordResetService import PasswordResetService
from injector import inject
from users.docs.api_docs import password_reset_request_docs

@password_reset_request_docs
class PasswordResetRequestView(APIView):
    permission_classes = [AllowAny]

    @inject
    def __init__(self, service: PasswordResetService=None):
        self.service = service

    def post(self, request):
        data = dict()
        data['email'] = request.data.get('email') if request.data.get('email') else request.user.email
        data, status = self.service.request(data)
        return Response(data, status=status)