from django.db import models
from .RepositoryInterface import RepositoryInterface
from .AdapterInterface import AdapterInterface
from typing import List, TypeVar, Generic

T = TypeVar('T')

class BaseRepository(RepositoryInterface[T]):
    def __init__(self, adapter: AdapterInterface):
        self.adapter = adapter
    
    def get(self, id: int) -> T:
        return self.adapter.get(id)
    
    def all(self) -> List[T]:
        return self.adapter.all()
    
    def filter(self, **kwargs) -> List[T]:
        return self.adapter.filter(**kwargs)
    
    def create(self, entity: T) -> T:
        return self.adapter.create(entity)
    
    def update(self, entity: T) -> T:
        return self.adapter.update(entity)
    
    def delete(self, entity: T):
        self.adapter.delete(entity)