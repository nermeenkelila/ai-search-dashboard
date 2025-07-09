from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from injector import inject
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from branches.Services.SourceCodeService import SourceCodeService
# Create your views here.
class SyncSourceCodeView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: SourceCodeService=None):
        self.service = service

    def get(self, request) -> Response:
        response, code = self.service.sync()
        return Response(response, code)