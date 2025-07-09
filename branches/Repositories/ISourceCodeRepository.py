
from abc import ABC, abstractmethod
from typing import List, TypeVar
from rest_framework.utils import serializer_helpers

T = TypeVar('T')

class ISourceCodeRepository():

    @abstractmethod
    def all(self) -> List[T]:
        pass
    
    @abstractmethod
    def get(self, id: int):
        pass

    @abstractmethod
    def filter(self, **kwargs) -> List[T]:
        pass

    @abstractmethod
    def getOrCreate(self, data: serializer_helpers.ReturnDict)  -> T:
        pass
