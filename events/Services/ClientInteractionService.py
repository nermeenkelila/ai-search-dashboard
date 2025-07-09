
from ..Repositories.IClientInteractionRepository import IClientInteractionRepository
from ..serializers import ClientInteractionSerializer
from injector import inject
from rest_framework import status
from rest_framework.response import Response


class ClientInteractionService:

    @inject
    def __init__(self, repository: IClientInteractionRepository):
        self.repository = repository

    def get(self):
        items = self.repository.all()
        serializer = ClientInteractionSerializer(items, many=True)
        return serializer
    
    def updateOrCreate(self, data: dict):
        serializer = ClientInteractionSerializer(data=data)
        if serializer.is_valid():
            serializer.validated_data['query'] = serializer.validated_data.pop('query_id')
            response, created = self.repository.updateOrCreate(serializer.validated_data)
            item = ClientInteractionSerializer(response)
            if(created):
                return item.data, status.HTTP_201_CREATED
            return item.data, status.HTTP_200_OK
        return serializer.errors, status.HTTP_400_BAD_REQUEST
    
    def getQueryDetails(self,query_id: int):
        item = self.repository.getQueryDetails(query_id)
        if item:
            serializer = ClientInteractionSerializer(item)
            return serializer
        return Response(status=status.HTTP_404_NOT_FOUND)


