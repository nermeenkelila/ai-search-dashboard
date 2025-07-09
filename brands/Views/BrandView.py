from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from injector import inject
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from brands.Services.BrandService import BrandService
from brands.docs.api_docs import brands_list_docs

# Create your views here.
@brands_list_docs
class BrandView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: BrandService=None):
        self.service = service

    def get(self, request) -> Response:
        serializer = self.service.get()
        return Response(serializer.data, status=status.HTTP_200_OK)