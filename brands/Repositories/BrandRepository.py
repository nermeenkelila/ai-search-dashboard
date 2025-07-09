
from app.Repositories.BaseRepository import BaseRepository
from app.Repositories.SqlAdapterRepository import SqlAdapterRepository
from injector import inject
from brands.models import Brand
from .IBrandRepository import IBrandRepository
from rest_framework.utils import serializer_helpers

class BrandRepository(BaseRepository, IBrandRepository):

    @inject
    def __init__(self): 
        super().__init__(SqlAdapterRepository(Brand))

    def getOrCreate(self, data: serializer_helpers.ReturnDict):
        return Brand.objects.get_or_create(
            name= data['name'],  # lookup fields
            defaults=data
        )
