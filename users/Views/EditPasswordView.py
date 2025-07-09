from injector import inject
from rest_framework.views import APIView
from rest_framework.response import Response
from users.Services.PasswordResetService import PasswordResetService
from users.docs.api_docs import edit_password_docs
from rest_framework.permissions import IsAuthenticated

@edit_password_docs
class EditPasswordView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: PasswordResetService=None):
        self.service = service
        
    def post(self, request):
        data, status = self.service.editPassword(request)
        return Response(data, status=status)