
from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from integrations.serializers import APIKeySerializer
from users.permissions import IsDjangoAdmin
from integrations.models import APIKey

# Create your views here.
class APIKeyView(APIView):

    permission_classes = [IsAuthenticated, IsDjangoAdmin]

    def get(self, request) -> Response:
        items = APIKey.objects.all()
        serializer = APIKeySerializer(items, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)