from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.DetailedSearchesService import DetailedSearchesService
from injector import inject
from rest_framework import status
from ..docs.api_docs import total_searches_docs

@total_searches_docs
class TotalSearchesView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: DetailedSearchesService=None):
        self.service = service

    def get(self, request) -> Response:
        totalSearchData = self.service.totalSearches(request.query_params)
        return Response(totalSearchData, status=status.HTTP_200_OK)