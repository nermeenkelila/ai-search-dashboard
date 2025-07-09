from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from injector import inject
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from branches.Services.SourceCodeService import SourceCodeService
from branches.docs.api_docs import source_codes_list_docs

@source_codes_list_docs
class SourceCodeView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: SourceCodeService=None):
        self.service = service

    def get(self, request) -> Response:
        serializer = self.service.get()
        return Response(serializer.data, status=status.HTTP_200_OK)