from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from injector import inject
from rest_framework.permissions import IsAuthenticated
from categories.Services.CategoryService import CategoryService

# Create your views here.
class SyncCategoryView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: CategoryService=None):
        self.service = service

    def get(self, request) -> Response:
        response, code = self.service.sync()
        return Response(response, code)