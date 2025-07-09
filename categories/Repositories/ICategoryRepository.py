
from abc import ABC, abstractmethod
from typing import List, TypeVar

T = TypeVar('T')

class ICategoryRepository():

    @abstractmethod
    def all(self) -> List[T]:
        pass
    
    @abstractmethod
    def get(self, id: int):
        pass

    @abstractmethod
    def filter(self, **kwargs) -> List[T]:
        pass
