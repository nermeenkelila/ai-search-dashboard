from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from ..Services.QueryLogsService import QueryLogsService
from injector import inject
from ..docs.api_docs import query_logs_docs

@query_logs_docs
class QueryLogsView(APIView):

    permission_classes = [AllowAny]

    @inject
    def __init__(self, service: QueryLogsService=None):
        self.service = service

    def get(self, request) -> Response:
        serializer = self.service.get()
        return Response(serializer.data, status=200)

    def post(self, request) -> Response:
        data, status = self.service.post(request.data)
        return Response(data, status=status)