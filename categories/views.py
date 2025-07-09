from django.shortcuts import render

import enum
from rest_framework.views import APIView
from rest_framework.response import Response
from injector import inject
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .Services.CategoryService import CategoryService
from .docs.api_docs import categories_list_docs

# Create your views here.
@categories_list_docs
class CategoryView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: CategoryService=None):
        self.service = service

    def get(self, request) -> Response:
        serializer = self.service.get(request.query_params)
        return Response(serializer.data, status=status.HTTP_200_OK)
