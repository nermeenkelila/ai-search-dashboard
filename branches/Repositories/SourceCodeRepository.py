
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from injector import inject
from branches.models import SourceCode
from .ISourceCodeRepository import ISourceCodeRepository
from rest_framework.utils import serializer_helpers

class SourceCodeRepository(BaseRepository, ISourceCodeRepository):

    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(SourceCode))

    def getOrCreate(self, data: serializer_helpers.ReturnDict):
        return SourceCode.objects.get_or_create(
            name= data['code'],  # lookup fields
            defaults=data
        )
