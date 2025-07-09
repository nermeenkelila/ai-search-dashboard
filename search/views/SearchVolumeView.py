from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.SearchVolumeService import SearchVolumeService
from injector import inject
from rest_framework import status
from ..docs.api_docs import searches_volumn_docs


@searches_volumn_docs
class SearchVolumeView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: SearchVolumeService=None):
        self.service = service

    def get(self, request) -> Response:
        searchVolumeData = self.service.execute(request.query_params)
        return Response(searchVolumeData, status= status.HTTP_200_OK)