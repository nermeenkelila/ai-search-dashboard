from django.db import models
from .AdapterInterface import AdapterInterface
from typing import List, TypeVar

T = TypeVar('T')

class SqlAdapterRepository(AdapterInterface[T]):
    def __init__(self, model_class: models.Model):
        self.model_class = model_class
    
    def get(self, id: int) -> T:
        return self.model_class.objects.get(pk=id)
    
    def all(self) -> List[T]:
        return self.model_class.objects.all()
    
    def filter(self, **kwargs) -> List[T]:
        return self.model_class.objects.filter(**kwargs)
    
    def create(self, entity: T) -> T:
        entity.save()
        return entity
    
    def update(self, entity: T) -> T:
        entity.save()
        return entity
    
    def delete(self, entity: T):
        entity.delete()