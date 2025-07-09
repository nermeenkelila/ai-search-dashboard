from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.DetailedSearchesService import DetailedSearchesService
from injector import inject
from rest_framework import status
from ..docs.api_docs import searches_docs

@searches_docs
class TopSearchesView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: DetailedSearchesService=None):
        self.service = service

    def get(self, request) -> Response:
        topSearchData = self.service.topSearches(request.query_params)
        return Response(topSearchData, status=status.HTTP_200_OK)