from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.StatsService import StatsService
from injector import inject
from rest_framework import status
from ..docs.api_docs import search_stats_docs

@search_stats_docs
class StatsView(APIView):

    permission_classes = [IsAuthenticated]

    @inject
    def __init__(self, service: StatsService=None):
        self.service = service

    def get(self, request) -> Response:
        stats = self.service.getTotalSearchesCount(request.query_params)
        zero_result_queries =  self.service.getZeroResultQueries(request.query_params)
        zero_result_queries_percentage = round((zero_result_queries / stats['unique_queries']) * 100) if stats['unique_queries'] else 0
         
        data = {
            'total_searches': stats['total_queries'],
            'unique_search_queries' : stats['unique_queries'],
            'zero_result_queries_percentage' : zero_result_queries_percentage
        }
        return Response(data, status=status.HTTP_200_OK)