from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from injector import inject
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from brands.Services.BrandService import BrandService
# Create your views here.
class SyncBrandView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: BrandService=None):
        self.service = service

    def get(self, request) -> Response:
        response, code = self.service.sync()
        return Response(response, code)