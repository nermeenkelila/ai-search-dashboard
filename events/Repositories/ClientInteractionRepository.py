
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from ..models import ClientInteraction
from rest_framework.utils import serializer_helpers
from injector import inject
from django.utils import timezone
from ..models import ClientInteraction
from injector import singleton
from typing import List, TypeVar
from .IClientInteractionRepository import IClientInteractionRepository

T = TypeVar('T')

@singleton
class ClientInteractionRepository(BaseRepository, IClientInteractionRepository):
    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(ClientInteraction))

    def updateOrCreate(self, data: serializer_helpers.ReturnDict) -> T:
        data['updated_at'] = timezone.now()
        return ClientInteraction.objects.update_or_create(
            query= data['query'],  # lookup fields
            defaults=data
        )
     
    def getQueryDetails(self, query_id: int):
        return ClientInteraction.objects.filter(query__id= query_id)
    
    def countOfClickedQueries(self, query: str):
        return  ClientInteraction.objects.filter(
            query__query=query,
            is_added_to_cart=True
        ).count()
    
    def countOfEachClickedQueries(self, query_id: int):
        return  ClientInteraction.objects.filter(
            query = query_id,
            is_added_to_cart=True
        ).count()
