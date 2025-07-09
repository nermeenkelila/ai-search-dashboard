from abc import ABC, abstractmethod
from typing import List, TypeVar, Generic

T = TypeVar('T')

class RepositoryInterface(ABC, Generic[T]):
    @abstractmethod
    def get(self, id: int) -> T:
        pass
    
    @abstractmethod
    def all(self) -> List[T]:
        pass
    
    @abstractmethod
    def filter(self, **kwargs) -> List[T]:
        pass
    
    @abstractmethod
    def create(self, entity: T) -> T:
        pass
    
    @abstractmethod
    def update(self, entity: T) -> T:
        pass
    
    @abstractmethod
    def delete(self, entity: T):
        pass