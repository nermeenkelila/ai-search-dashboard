
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import Group
from users.Serializers.RoleSerializer import RoleSerializer
from users.docs.api_docs import roles_docs

@roles_docs
class RoleView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request) -> Response:
        items = Group.objects.all().order_by('id')
        serializer = RoleSerializer(items, many=True)
        return Response(serializer.data, status=200)