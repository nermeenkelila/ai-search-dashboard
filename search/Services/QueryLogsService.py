
from ..Repositories.IQueryLogsRepository import IQueryLogsRepository
from ..serializers import QueryLogsSerializer
from injector import inject
from rest_framework import status

class QueryLogsService:

    @inject
    def __init__(self, repository: IQueryLogsRepository):
        self.repository = repository

    def get(self):
        items = self.repository.all()[:10]
        serializer = QueryLogsSerializer(items, many=True)
        return serializer
    
    def post(self, data: dict):
        serializer = QueryLogsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return serializer.data, status.HTTP_201_CREATED
        return serializer.errors,  status.HTTP_400_BAD_REQUEST
