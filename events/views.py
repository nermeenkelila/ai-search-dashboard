from rest_framework.views import APIView
from rest_framework.response import Response
from .Services.ClientInteractionService import ClientInteractionService
from injector import inject
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .docs.api_docs import client_interaction_docs

@client_interaction_docs
class ClientInteractionView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: ClientInteractionService=None):
        self.service = service

    def get(self, request) -> Response:
        serializer = self.service.get()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request) -> Response:
        data, status = self.service.updateOrCreate(request.data)
        return Response(data, status=status)